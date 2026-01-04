import pdfplumber
import os
from sklearn.metrics.pairwise import cosine_similarity


class PDFProcessor:
    @staticmethod
    def extract_text(pdf_path):
        """提取PDF文本内容（CPU优化：限制页数+长度）"""
        text = ""
        try:
            with pdfplumber.open(pdf_path) as pdf:
                # 进一步减少处理页数（i5 CPU适配，最多8页）
                pages_to_process = min(8, len(pdf.pages))
                # 只处理前4+后4页，平衡内容完整性和CPU消耗
                process_indices = list(range(min(4, pages_to_process))) + list(range(max(0, pages_to_process-4), pages_to_process))
                for i in process_indices:
                    page = pdf.pages[i]
                    page_text = page.extract_text() or ""
                    text += page_text[:1000]  # 单页文本截断，控制总长度
            # 总文本长度限制，避免嵌入计算量过大
            return text[:3000]
        except Exception as e:
            print(f"处理PDF出错: {e}")
            return ""

    @staticmethod
    def classify_paper(text, topics, model):
        """简单分类：计算文本与主题的相似度（CPU优化）"""
        if not text or not topics:
            return "other"

        # 生成文本嵌入（截断文本）
        text_embedding = model.get_text_embedding(text[:512])
        # 批量生成主题嵌入，减少CPU调用次数
        topic_embeddings = model.get_text_embedding(topics)

        # 简化相似度计算，降低CPU负载
        similarities = cosine_similarity([text_embedding], topic_embeddings)[0]
        max_idx = similarities.argmax()

        return topics[max_idx] if similarities[max_idx] > 0.3 else "other"