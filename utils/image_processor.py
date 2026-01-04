from PIL import Image
import os
import glob
from tqdm import tqdm  # 进度条提示（需添加到requirements.txt）
from models.loader import ModelLoader
from utils.db_operation import VectorDB
import uuid  # 生成唯一图像ID


class ImageProcessor:
    def __init__(self):
        """初始化处理器（关联模型加载和向量数据库）"""
        self.model_loader = ModelLoader()  # 复用已实现的模型加载逻辑
        self.vector_db = VectorDB()  # 复用已实现的向量数据库操作
        self.supported_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')

    @staticmethod
    def load_image(image_path):
        """加载图像并返回PIL对象（CPU内存优化）"""
        try:
            with Image.open(image_path) as img:
                # 缩放图像到固定尺寸，减少CLIP计算量（适配i5 CPU）
                img = img.convert("RGB").resize((224, 224), Image.Resampling.LANCZOS)
                return img
        except Exception as e:
            print(f"图像加载错误 [{image_path}]: {str(e)}")
            return None

    @staticmethod
    def is_valid_image(file_path):
        """检查文件是否为有效的图像格式（补全存在性校验）"""
        if not os.path.exists(file_path):
            return False
        valid_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')
        return file_path.lower().endswith(valid_extensions)

    def process_single_image(self, image_path):
        """处理单张图像：校验→加载→生成嵌入→存入数据库"""
        # 1. 有效性校验
        if not self.is_valid_image(image_path):
            print(f"跳过无效图像文件: {image_path}")
            return False

        # 2. 加载图像
        img = self.load_image(image_path)
        if img is None:
            return False

        # 3. 生成图像嵌入（复用ModelLoader的CPU优化逻辑）
        embedding = self.model_loader.get_image_embedding(img)

        # 4. 构造元数据（便于后续查询结果展示）
        image_id = str(uuid.uuid4())  # 生成唯一ID
        metadata = {
            "image_path": os.path.abspath(image_path),
            "file_name": os.path.basename(image_path),
            "file_size": os.path.getsize(image_path) / 1024  # 单位：KB
        }

        # 5. 存入向量数据库
        self.vector_db.add_image(image_id, embedding, metadata)
        print(f"成功处理并入库图像: {os.path.basename(image_path)}")
        return True

    def batch_process_images(self, folder_path, recursive=False):
        """批量处理文件夹内图像（支持递归扫描子文件夹）"""
        if not os.path.isdir(folder_path):
            print(f"错误：文件夹不存在 → {folder_path}")
            return

        # 构建文件搜索路径
        search_pattern = os.path.join(folder_path, "**", "*") if recursive else os.path.join(folder_path, "*")

        # 获取所有候选文件
        image_files = [f for f in glob.glob(search_pattern, recursive=recursive) if self.is_valid_image(f)]

        if not image_files:
            print(f"未在文件夹 {folder_path} 中找到有效图像文件")
            return

        # 批量处理（添加进度条）
        print(f"开始批量处理 {len(image_files)} 张图像...")
        success_count = 0
        for file_path in tqdm(image_files, desc="处理进度"):
            if self.process_single_image(file_path):
                success_count += 1

        print(f"\n批量处理完成：成功入库 {success_count}/{len(image_files)} 张图像")

    def text_to_image_search(self, query_text, top_k=3):
        """以文搜图核心逻辑：文本→嵌入→向量匹配→返回结果"""
        if not query_text.strip():
            print("错误：查询文本不能为空")
            return None

        # 1. 生成查询文本的CLIP嵌入（需与图像嵌入同源）
        query_embedding = self.model_loader.get_clip_text_embedding(query_text)

        # 2. 向量数据库检索
        search_result = self.vector_db.search_image(query_embedding, top_k=top_k)

        # 3. 结果格式化（便于主函数调用和展示）
        formatted_results = []
        for i in range(len(search_result["metadatas"][0])):
            metadata = search_result["metadatas"][0][i]
            distance = search_result["distances"][0][i]  # 余弦距离：越小越相似
            formatted_results.append({
                "rank": i + 1,
                "file_name": metadata["file_name"],
                "file_path": metadata["image_path"],
                "file_size": f"{metadata['file_size']:.2f}KB",
                "similarity_score": f"{(1 - distance) * 100:.2f}%"  # 转换为相似度得分（0-100%）
            })

        return formatted_results