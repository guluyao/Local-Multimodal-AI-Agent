import warnings
# 屏蔽torchvision的图片扩展加载警告
warnings.filterwarnings('ignore', message='Failed to load image Python extension')

import os
import sys
import shutil
# 从 models/clip 文件夹下的 loader.py 中导入 ModelLoader
from models.loader import ModelLoader
from utils.db_operation import VectorDB  # 对应utils/db_operation.py
from utils.image_processor import ImageProcessor
from utils.pdf_processor import PDFProcessor

# 单例模型加载（统一使用ModelLoader，确保文本/图像嵌入同源）
model_loader = None

def get_model_loader():
    global model_loader
    if model_loader is None:
        model_loader = ModelLoader()  # 初始化CPU优化的模型组合（文本+CLIP）
    return model_loader

# 单例数据库加载
db_instance = None

def get_singleton_db():
    global db_instance
    if db_instance is None:
        db_instance = VectorDB()
    return db_instance

# ---------------------- 论文相关功能（优化整合，复用PDFProcessor）----------------------
def process_single_paper(file_path, topics=None):
    """处理单篇论文：提取文本→分类→嵌入→入库（复用PDFProcessor逻辑）"""
    try:
        model_loader = get_model_loader()
        db = get_singleton_db()
        pdf_processor = PDFProcessor()

        # 校验PDF有效性
        if not os.path.exists(file_path):
            print(f"❌ 论文文件不存在：{file_path}")
            return
        if not file_path.lower().endswith('.pdf'):
            print(f"❌ 非PDF文件：{file_path}")
            return

        # 提取PDF文本（使用PDFProcessor的CPU优化版本）
        paper_text = pdf_processor.extract_text(file_path)
        if not paper_text:
            print(f"⚠️ 论文无有效文本，但仍尝试归类：{file_path}")

        # 解析主题列表
        topic_list = [t.strip() for t in topics.split(",")] if topics else []
        topic = "other"

        if topic_list:
            # 单个主题：强制归类；多个主题：自动分类（复用PDFProcessor的相似度逻辑）
            if len(topic_list) == 1:
                topic = topic_list[0]
            else:
                topic = pdf_processor.classify_paper(paper_text, topic_list, model_loader)

        # 生成论文嵌入（使用ModelLoader的文本嵌入接口，保持一致性）
        paper_embedding = model_loader.get_text_embedding(paper_text) if paper_text else model_loader.get_text_embedding(os.path.basename(file_path))
        paper_name = os.path.splitext(os.path.basename(file_path))[0]
        paper_id = f"paper_{paper_name.replace('.', '_').replace(' ', '_')}"

        # 入库
        db.add_paper(
            paper_id=paper_id,
            embedding=paper_embedding.tolist(),
            metadata={
                "name": paper_name,
                "path": os.path.abspath(file_path),
                "topic": topic
            }
        )
        print(f"✅ 论文 {os.path.basename(file_path)} 入库成功（分类：{topic}）！")
    except Exception as e:
        print(f"❌ 处理论文 {file_path} 失败：{str(e)}")

def search_paper(query, top_k=3):
    """根据关键词检索论文（优化嵌入生成逻辑）"""
    try:
        model_loader = get_model_loader()
        db = get_singleton_db()

        # 生成查询嵌入（使用统一的文本嵌入接口）
        query_embedding = model_loader.get_text_embedding(query).tolist()
        results = db.search_paper(query_embedding, top_k=top_k)

        print(f"\n=== 关于 '{query}' 的论文搜索结果 ===")
        if not results['metadatas'][0]:
            print("❌ 未找到匹配论文")
            return

        for idx, meta in enumerate(results['metadatas'][0]):
            sim = 1 - results['distances'][0][idx]  # 余弦距离转相似度（0-1）
            print(f"{idx + 1}. 名称：{meta['name']}")
            print(f"   路径：{meta['path']}")
            print(f"   分类：{meta['topic']} | 相似度：{sim:.4f}\n")
    except Exception as e:
        print(f"❌ 检索论文失败：{str(e)}")

def organize_papers():
    """将库中论文按topic归档（保持原有逻辑，优化路径显示）"""
    try:
        db = get_singleton_db()
        paper_data = db.paper_collection.get()

        # 创建根目录
        root_dir = "./data/organized/papers"
        os.makedirs(root_dir, exist_ok=True)

        for idx, meta in enumerate(paper_data['metadatas']):
            if not meta or 'path' not in meta or 'topic' not in meta:
                continue

            # 创建分类文件夹
            topic_dir = os.path.join(root_dir, meta['topic'])
            os.makedirs(topic_dir, exist_ok=True)

            # 论文源路径和目标路径（复制而非移动，避免原文件丢失）
            src_path = meta['path']
            dst_name = os.path.basename(src_path)
            dst_path = os.path.join(topic_dir, dst_name)

            # 复制文件（跳过已存在的）
            if os.path.exists(dst_path):
                print(f"⚠️ 跳过已存在文件：{dst_name}")
                continue

            shutil.copy2(src_path, dst_path)
            print(f"✅ 归档成功：{meta['topic']}/{dst_name}")

        print(f"\n📁 论文批量整理完成！归档路径：{os.path.abspath(root_dir)}")
    except Exception as e:
        print(f"❌ 整理论文失败：{str(e)}")

# ---------------------- 新增：图像相关功能（基于完善的ImageProcessor）----------------------
def add_single_image(image_path):
    """添加单张图像：校验→嵌入→入库（对应add_paper，补充单图添加功能）"""
    try:
        image_processor = ImageProcessor()
        print(f"📷 开始处理单张图像：{os.path.basename(image_path)}")
        # 调用ImageProcessor的单图处理方法
        success = image_processor.process_single_image(image_path)
        if success:
            print(f"✅ 单张图像 {os.path.basename(image_path)} 入库成功！")
    except Exception as e:
        print(f"❌ 处理单张图像失败：{str(e)}")

def index_images(folder_path, recursive=False):
    """批量索引本地图像库：扫描→嵌入→入库（支持递归扫描子文件夹）"""
    try:
        image_processor = ImageProcessor()  # 初始化图像处理器（自动关联模型和DB）

        print(f"📷 开始索引图像文件夹：{folder_path}（递归扫描：{recursive}）")
        image_processor.batch_process_images(folder_path, recursive=recursive)
    except Exception as e:
        print(f"❌ 索引图像失败：{str(e)}")

def search_image(query, top_k=3):
    """以文搜图：文本查询→匹配图像→返回结果"""
    try:
        image_processor = ImageProcessor()
        results = image_processor.text_to_image_search(query, top_k=top_k)

        print(f"\n=== 关于 '{query}' 的图像搜索结果 ===")
        if not results:
            print("❌ 未找到匹配图像")
            return

        for res in results:
            print(f"{res['rank']}. 文件名：{res['file_name']}")
            print(f"   路径：{res['file_path']}")
            print(f"   大小：{res['file_size']} | 相似度：{res['similarity_score']}\n")
    except Exception as e:
        print(f"❌ 检索图像失败：{str(e)}")

def clear_image_records():
    """清空所有图像索引记录（对应论文模块，补充选择性清空功能）"""
    try:
        confirm = input("⚠️  确认要清空所有图像索引记录吗？（输入 y 确认，其他键取消）：")
        if confirm.lower() != "y":
            print("✅ 已取消清空操作")
            return
        db = get_singleton_db()
        # 清空图像集合
        image_ids = db.image_collection.get()["ids"]
        if image_ids:
            db.image_collection.delete(ids=image_ids)
            print("✅ 所有图像索引记录已清空！")
        else:
            print("ℹ️  图像索引记录为空，无需清空")
    except Exception as e:
        print(f"❌ 清空图像记录失败：{str(e)}")

def clear_all_records():
    """清空所有索引记录（论文+图像，补充全量清空功能）"""
    try:
        confirm = input("⚠️  确认要清空所有论文和图像索引记录吗？（输入 y 确认，其他键取消）：")
        if confirm.lower() != "y":
            print("✅ 已取消清空操作")
            return
        db = get_singleton_db()
        # 清空论文集合
        paper_ids = db.paper_collection.get()["ids"]
        if paper_ids:
            db.paper_collection.delete(ids=paper_ids)
        # 清空图像集合
        image_ids = db.image_collection.get()["ids"]
        if image_ids:
            db.image_collection.delete(ids=image_ids)
        print("✅ 所有索引记录（论文+图像）已清空！")
    except Exception as e:
        print(f"❌ 清空所有记录失败：{str(e)}")

def print_help():
    print("📖 本地多模态AI助手 - 使用说明：")
    print("=" * 50)
    # 论文相关命令
    print("【论文管理】")
    print("  添加论文：python main.py add_paper <PDF路径> [--topics <主题1,主题2,...>]")
    print("    示例：python main.py add_paper ./papers/transformer.pdf --topics 'NLP,CV'")
    print("  检索论文：python main.py search_paper <检索关键词>")
    print("    示例：python main.py search_paper 'Transformer的核心架构'")
    print("  整理论文：python main.py organize_papers")
    print("    说明：将已入库论文按分类归档到 ./data/organized/papers")
    print()
    # 图像相关命令
    print("【图像管理】")
    print("  添加图像：python main.py add_image <图像路径>")
    print("    示例：python main.py add_image ./images/山峰.jpg")
    print("  索引图像：python main.py index_images <图像文件夹路径> [--recursive]")
    print("    示例1：python main.py index_images ./images")
    print("    示例2：python main.py index_images ./images --recursive")
    print("  以文搜图：python main.py search_image <文本描述>")
    print("    示例：python main.py search_image '海边的日落'")
    print()
    # 系统操作
    print("【系统操作】")
    print("  清空图像索引：python main.py clear_image")
    print("  清空所有索引：python main.py clear_all")
    print("  查看帮助：    python main.py --help  或  python main.py -h")
    print("=" * 50)
# ---------------------- 主函数（补充图像相关命令）----------------------
def main():
    if len(sys.argv) < 2:
        print_help()  # 直接调用
        return
        print("📖 本地多模态AI助手 - 使用说明：")
        print("=" * 50)
        # 论文相关命令
        print("【论文管理】")
        print("  添加论文：python main.py add_paper <PDF路径> --topics <主题1,主题2,...>")
        print("    示例：python main.py add_paper ./papers/transformer.pdf --topics 'NLP,CV'")
        print("  检索论文：python main.py search_paper <检索关键词>")
        print("    示例：python main.py search_paper 'Transformer的核心架构'")
        print("  整理论文：python main.py organize_papers")
        print("    说明：将已入库论文按分类归档到 ./data/organized/papers")
        print()
        # 图像相关命令
        print("【图像管理】")
        print("  索引图像：python main.py index_images <图像文件夹路径> [--recursive]")
        print("    示例1（仅当前文件夹）：python main.py index_images ./images")
        print("    示例2（含子文件夹）：python main.py index_images ./images --recursive")
        print("  以文搜图：python main.py search_image <文本描述>")
        print("    示例：python main.py search_image '海边的日落'")
        print("=" * 50)
        return

    command = sys.argv[1]
    # 优先检查帮助命令
    if command in ("--help", "-h"):
        # 直接调用打印帮助信息的逻辑
        print_help()
        return

    # 论文相关命令
    if command == "add_paper":
        if len(sys.argv) < 3:
            print("❌ 缺少参数！示例：python main.py add_paper ./papers/xxx.pdf --topics 'NLP'")
            return
        pdf_path = sys.argv[2]
        topics = None
        if "--topics" in sys.argv:
            topics_idx = sys.argv.index("--topics") + 1
            if topics_idx < len(sys.argv):
                topics = sys.argv[topics_idx]
        process_single_paper(pdf_path, topics)

    elif command == "search_paper":
        if len(sys.argv) < 3:
            print("❌ 缺少检索关键词！示例：python main.py search_paper '图像识别'")
            return
        query = " ".join(sys.argv[2:])
        search_paper(query)

    elif command == "organize_papers":
        organize_papers()

    # 图像相关命令
    elif command == "add_image":
        if len(sys.argv) < 3:
            print("❌ 缺少图像路径！示例：python main.py add_image ./images/山峰.jpg")
            return
        image_path = sys.argv[2]
        add_single_image(image_path)

    elif command == "index_images":
        if len(sys.argv) < 3:
            print("❌ 缺少图像文件夹路径！示例：python main.py index_images ./images")
            return
        folder_path = sys.argv[2]
        recursive = "--recursive" in sys.argv
        index_images(folder_path, recursive)

    elif command == "search_image":
        if len(sys.argv) < 3:
            print("❌ 缺少文本描述！示例：python main.py search_image '绿色的森林'")
            return
        query = " ".join(sys.argv[2:])
        search_image(query)

    elif command == "clear_image":
        clear_image_records()

    elif command == "clear_all":
        clear_all_records()

    else:
        print(f"❌ 未知命令：{command}")
        print(
            "📖 支持的命令：add_paper / search_paper / organize_papers / add_image / index_images / search_image / clear_image / clear_all")


if __name__ == "__main__":
    main()