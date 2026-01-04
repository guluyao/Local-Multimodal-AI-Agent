import chromadb
from chromadb.config import Settings
import os


class VectorDB:
    def __init__(self, db_path="./data/chroma_db"):
        """初始化向量数据库（适配新版ChromaDB，解决废弃配置报错）"""
        # 确保数据库目录存在
        os.makedirs(db_path, exist_ok=True)

        # ========== 关键修改：新版ChromaDB客户端初始化方式 ==========
        self.client = chromadb.PersistentClient(
            path=db_path,  # 替代原persist_directory
            settings=Settings(
                anonymized_telemetry=False,  # 禁用匿名统计
                allow_reset=True
            )
        )

        # 创建/获取集合（CPU友好的索引配置）
        self.paper_collection = self.client.get_or_create_collection(
            "papers",
            metadata={"hnsw:space": "cosine", "hnsw:construction_ef": 10}
        )
        self.image_collection = self.client.get_or_create_collection(
            "images",
            metadata={"hnsw:space": "cosine", "hnsw:construction_ef": 10}
        )

    def add_paper(self, paper_id, embedding, metadata):
        """添加论文向量到数据库（CPU批量优化）"""
        self.paper_collection.add(
            ids=[paper_id],
            embeddings=[embedding],
            metadatas=[metadata]
        )

    def search_paper(self, query_embedding, top_k=3):
        """搜索相关论文（CPU轻量检索）"""
        return self.paper_collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=["metadatas", "distances"]
        )

    def add_image(self, image_id, embedding, metadata):
        """添加图像向量到数据库（补全持久化）"""
        self.image_collection.add(
            ids=[image_id],
            embeddings=[embedding],
            metadatas=[metadata]
        )

    def search_image(self, query_embedding, top_k=3):
        """搜索相关图像（CPU轻量检索）"""
        return self.image_collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=["metadatas", "distances"]
        )