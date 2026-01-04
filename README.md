# 本地AI智能文献与图像管理助手

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![CPU Optimized](https://img.shields.io/badge/optimized-i5%20CPU-orange)
![Status](https://img.shields.io/badge/status-active-success)
![Dependencies](https://img.shields.io/badge/dependencies-up%20to%20date-green)
![License](https://img.shields.io/badge/license-MIT-yellowgreen)

**基于多模态AI的本地智能知识库管理工具 | 隐私优先 · 轻量化 · 高效易用**

[项目简介](#项目简介) • [核心功能](#核心功能) • [快速开始](#快速开始) • [项目结构](#项目结构) • [技术实现](#技术实现) • [使用示例](#使用示例) • [常见问题](#常见问题)

</div>

## 项目简介

本项目是一款基于Python开发的**本地多模态AI智能助手**，专为解决科研/学习中「文献杂乱、图像难检索」的痛点设计。区别于传统文件名检索，工具采用多模态神经网络技术，实现对文献内容、图像语义的深度理解，支持**语义搜索、自动分类、批量处理**等核心功能。

### 核心优势
- 🛡️ **隐私安全优先**：完全本地部署运行，无数据上传，保护学术资料和个人图像隐私
- ⚡ **轻量高效**：专为i5 CPU优化，无需GPU，8GB内存即可流畅运行，模型自动缓存避免重复下载
- 🔍 **精准语义理解**：基于内容而非文件名检索，支持自然语言提问（如“Transformer的核心架构”）
- 📚 **全场景管理**：统一管理PDF文献与多格式图像，覆盖科研、学习、日常素材整理需求
- 🎯 **零学习成本**：命令行一键操作，支持单文件/批量处理，无需复杂配置
- 🔧 **高度可扩展**：模块化设计，支持替换模型、新增分类主题、扩展功能模块

## 核心功能

### 📚 智能文献管理
| 功能                | 描述                                                                 |
|---------------------|----------------------------------------------------------------------|
| 语义搜索            | 自然语言查询论文内容（如“图像复原的损失函数设计”），返回相似度排序结果 |
| 自动主题分类        | 新增论文时自动识别主题（CV/NLP/RL/Multimodal），支持手动指定主题强制归类 |
| 批量整理归档        | 一键扫描已入库论文，按主题自动归档到对应分类文件夹                  |
| 文本嵌入索引        | 提取论文核心文本生成向量索引，支持快速定位相关文献                  |
| 灵活主题配置        | 支持自定义分类主题（如新增“推荐系统”“数据挖掘”等）                  |

### 🖼️ 智能图像管理
| 功能                | 描述                                                                 |
|---------------------|----------------------------------------------------------------------|
| 单图添加入库        | 支持单张图像快速校验、嵌入生成并入库，操作便捷                      |
| 批量图像索引        | 一键扫描本地图像文件夹（支持递归子文件夹），自动生成图像嵌入索引      |
| 以文搜图            | 自然语言描述搜索图像（如“海边的日落”“绿色的森林”），返回语义匹配结果 |
| 图像元数据记录      | 存储图像路径、大小、格式等元数据，检索结果直观展示                  |
| 索引选择性清空      | 支持单独清空图像索引，不影响论文数据，操作更灵活                    |

### 🔗 规划中跨模态功能
| 功能                | 描述                                                                 |
|---------------------|----------------------------------------------------------------------|
| 以图搜文            | 上传图像（如论文截图、实验示意图），搜索相关主题的学术论文            |
| 全库统一检索        | 支持单查询同时匹配文献和图像（需手动开启跨模态检索模式）              |

## 快速开始

### 环境要求
- **操作系统**：Windows 10/11、macOS 10.15+、Ubuntu 18.04+
- **Python版本**：Python 3.8 及以上（推荐3.9/3.10，兼容性更佳）
- **硬件配置**：
  - CPU：Intel i5 及以上（或同性能AMD处理器）
  - 内存：8GB 及以上（4GB可用内存可运行，批量处理建议8GB+）
  - 硬盘：2GB 可用空间（用于模型缓存和数据库存储）
- **网络要求**：首次运行需联网下载预训练模型（约500MB），后续可离线使用

### 安装步骤

1. **克隆/下载项目**
```bash
# 克隆仓库（推荐）
git clone <your-repository-url>
cd local-ai-assistant

# 若未安装git，可直接下载项目压缩包并解压，进入项目根目录
```

2. **安装依赖包**
```bash
# 建议先创建虚拟环境（可选但推荐）
python -m venv venv
# Windows激活虚拟环境
venv\Scripts\activate
# macOS/Linux激活虚拟环境
source venv/bin/activate

# 安装依赖（国内用户可添加-i https://pypi.tuna.tsinghua.edu.cn/simple加速）
pip install -r requirements.txt
```

3. **验证安装**
```bash
python main.py --help
# 若输出使用说明，说明安装成功
```

### 核心命令清单（直接复制使用）

#### 一、文献管理
```bash
# 1. 添加单篇论文（自动分类，--topics可选，支持多主题）
python main.py add_paper "./data/papers/一体化图像复原.pdf" --topics "CV,NLP"

# 2. 语义搜索论文（支持自然语言查询）
python main.py search_paper "Transformer的核心架构是什么？"

# 3. 批量整理已入库论文（按主题归档）
python main.py organize_papers

# 4. 清空所有论文索引（谨慎使用！仅删索引不删原文件）
python main.py clear_paper_records
```

#### 二、图像管理
```bash
# 1. 添加单张图像（快速入库）
python main.py add_image "./data/images/山峰.jpg"

# 2. 批量索引图像文件夹（支持递归扫描子文件夹）
python main.py index_images "./data/images" --recursive

# 3. 以文搜图（自然语言描述查询）
python main.py search_image "海边的日落 金色沙滩"

# 4. 清空所有图像索引（谨慎使用！仅删索引不删原文件）
python main.py clear_image
```

#### 三、系统操作
```bash
# 1. 清空所有索引记录（论文+图像，谨慎使用！）
python main.py clear_all

# 2. 查看帮助文档（获取命令详情）
python main.py --help
```

## 项目结构

```
local-ai-assistant/
├── README.md                      # 项目说明文档（本文档）
├── main.py                        # 主程序入口（命令行调度）
├── requirements.txt               # Python依赖列表
├── .gitignore                     # Git忽略文件（避免上传缓存/配置）
├── data/                          # 数据存储目录（自动生成/维护）
│   ├── chroma_db/                 # ChromaDB向量数据库（持久化存储）
│   ├── organized/                 # 自动分类后的文件存储
│   │   └── papers/                # 分类后的论文文件夹（CV/NLP/RL等）
        └── images/                # 分类后的图像文件夹（CV/NLP/RL等）
│   ├── papers/                    # 原始论文存储目录（可自定义）
│   └── images/                    # 原始图像存储目录（可自定义）
├── models/                        # 模型缓存目录（自动下载）
│   ├── cache/                     # SentenceTransformer模型缓存
│   └── clip/                      # CLIP模型缓存
├── utils/                         # 核心工具模块
│   ├── db_operation.py            # 向量数据库操作（ChromaDB封装）
│   ├── image_processor.py         # 图像处理（加载/预处理/嵌入生成）
│   └── pdf_processor.py           # PDF处理（文本提取/分类/嵌入生成）
└── venv/                          # Python虚拟环境（可选，自行创建）
```

### 目录说明
- **data/**：所有用户数据存储目录，包含原始文件、分类文件、向量数据库，可直接备份迁移
- **models/**：预训练模型缓存目录，首次运行自动下载，删除后会重新下载（可共享给其他设备）
- **utils/**：核心功能模块，封装数据库、图像处理、PDF处理的底层逻辑，模块化设计便于维护
- **venv/**：Python虚拟环境目录，隔离项目依赖，避免与其他项目冲突

## 技术实现

### 核心技术栈
| 模块                | 技术选型                                 | 优势说明                                  |
|---------------------|------------------------------------------|-------------------------------------------|
| 文本嵌入            | SentenceTransformer (all-MiniLM-L6-v2)   | 轻量快速，CPU友好，语义表示能力强          |
| 图像嵌入/跨模态匹配 | CLIP (ViT-B/32)                          | OpenAI开源，图文对齐效果好，轻量化适配    |
| 向量数据库          | ChromaDB                                 | 无需服务器，嵌入式部署，支持余弦相似度检索 |
| PDF文本提取         | pdfplumber                               | 高精度文本提取，支持分页控制，CPU优化      |
| 图像处理            | Pillow (PIL)                             | 轻量高效，支持多格式图像加载与预处理      |
| 相似度计算          | scikit-learn (cosine_similarity)         | 高效稳定，适配CPU计算                      |
| 进度展示            | tqdm                                     | 批量处理时显示进度条，提升用户体验        |

### 核心流程

#### 1. 文献处理流程
```
PDF文件 → 有效性校验 → pdfplumber文本提取（CPU优化：限制页数/长度）→ 文本嵌入生成（all-MiniLM）→ 主题分类（余弦相似度匹配）→ 向量入库（ChromaDB）→ 物理文件归档（data/organized/papers）
```

#### 2. 图像处理流程
```
图像文件 → 有效性校验（格式+存在性）→ Pillow加载预处理（缩放/RGB转换）→ 图像嵌入生成（CLIP）→ 向量入库（ChromaDB）→ 记录元数据（路径/大小/格式）
```

#### 3. 检索流程
```
用户查询（文本）→ 生成对应嵌入向量 → ChromaDB余弦相似度检索 → 排序筛选Top-K结果 → 格式化输出（路径/相似度/分类）
```

### 性能优化设计
- **CPU适配**：禁用模型梯度计算、文本/图像尺寸截断、批量处理分块，降低CPU负载
- **内存优化**：单例模式管理模型/数据库/图像处理器连接，避免重复加载，节省内存
- **速度优化**：模型自动缓存、向量数据库持久化，首次加载后后续操作秒级响应
- **稳定性优化**：完善的异常处理（文件不存在、格式错误、内存不足等场景），避免程序崩溃

## 使用示例

### 示例1：文献管理全流程
```bash
# 1. 添加并分类论文
python main.py add_paper "data/papers/2025-ICCV2025-EAMamba_Efficient_All-Around_Vision_State_Space_Model_for_Image_Restoration_ICCV_2025_paper.pdf" --topics "CV"

# 输出示例：
# ✅ 论文 2025-ICCV2025-EAMamba_Efficient_All-Around_Vision_State_Space_Model_for_Image_Restoration_ICCV_2025_paper.pdf 入库成功（分类：CV）！

python main.py add_paper "data/papers/2025-CVPR2025-Navigating_Image_Restoration_with_VARs_Distribution_Alignment_Prior_CVPR_2025_paper.pdf" --topics "CV"
# ✅ 论文 2025-CVPR2025-Navigating_Image_Restoration_with_VARs_Distribution_Alignment_Prior_CVPR_2025_paper.pdf 入库成功（分类：CV）！

python main.py add_paper "data/papers/2025-ICCV2025-MOERL_When_Mixture-of-Experts_Meet_Reinforcement_Learning_for_Adverse_Weather_Image_ICCV_2025_paper.pdf" --topics "RL"
# ✅ 论文 2025-ICCV2025-MOERL_When_Mixture-of-Experts_Meet_Reinforcement_Learning_for_Adverse_Weather_Image_ICCV_2025_paper.pdf 入库成功（分类：RL）！
# 2. 语义搜索论文
python main.py search_paper "image restoration"

# 输出示例：
# 
# === 关于 'image restoration' 的论文搜索结果 ===
#1. 名称：2025-CVPR2025-Navigating_Image_Restoration_with_VARs_Distribution_Alignment_Prior_CVPR_2025_paper
#   路径：D:\课程资料\多模态机器学习\code\local-ai-assistant\data\papers\2025-CVPR2025-Navigating_Image_Restoration_with_VARs_Distribution_Alignment_Prior_CVPR_2025_paper.pdf       
#   分类：CV | 相似度：0.6373

#
#2. 名称：2025-ICCV2025-EAMamba_Efficient_All-Around_Vision_State_Space_Model_for_Image_Restoration_ICCV_2025_paper
#   路径：D:\课程资料\多模态机器学习\code\local-ai-assistant\data\papers\2025-ICCV2025-EAMamba_Efficient_All-Around_Vision_State_Space_Model_for_Image_Restoration_ICCV_2025_paper.pdf
#   分类：CV | 相似度：0.4854
#3. 名称：2025-ICCV2025-MOERL_When_Mixture-of-Experts_Meet_Reinforcement_Learning_for_Adverse_Weather_Image_ICCV_2025_paper
#   路径：D:\课程资料\多模态机器学习\code\local-ai-assistant\data\papers\2025-ICCV2025-MOERL_When_Mixture-of-Experts_Meet_Reinforcement_Learning_for_Adverse_Weather_Image_ICCV_2025_paper.pdf
#   分类：RL | 相似度：0.4818

# 3. 批量整理已入库论文
python main.py organize_papers

# 输出示例：
# ✅ 归档成功：NLP/Transformer.pdf
# ✅ 归档成功：NLP/Attention_is_All_You_Need.pdf
# 
# 📁 论文批量整理完成！归档路径：D:\local-ai-assistant\data\organized\papers
```

### 示例2：图像管理全流程
```bash
# 1. 添加单张图像
python main.py add_image "./data/images/山峰.jpg"

# 输出示例：
# 📷 开始处理单张图像：山峰.jpg
# 成功处理并入库图像: 山峰.jpg
# ✅ 单张图像 山峰.jpg 入库成功！

# 2. 批量索引图像文件夹（含子文件夹）
python main.py index_images "./data/images" --recursive

# 输出示例：
# 📷 开始索引图像文件夹：./data/images（递归扫描：True）
# 处理进度: 100%|██████████| 5/5 [00:03<00:00,  1.52it/s]
# 成功处理并入库图像: 海边日落.jpg
# 成功处理并入库图像: 森林.jpg
# 成功处理并入库图像: 城市夜景.jpg
# 成功处理并入库图像: 花朵.jpg
# 
# 批量处理完成：成功入库 5/5 张图像

# 3. 以文搜图
python main.py search_image "山顶的风景"

# 输出示例：
# 
# === 关于 '山顶的风景' 的图像搜索结果 ===
# 1. 文件名：山峰.jpg
#    路径：D:\local-ai-assistant\data\images\山峰.jpg
#    大小：124.57KB | 相似度：96.32%
#
# 2. 文件名：森林.jpg
#    路径：D:\local-ai-assistant\data\images\自然\森林.jpg
#    大小：892.34KB | 相似度：78.56%
```

### 示例3：系统操作（清空索引）
```bash
# 清空所有图像索引
python main.py clear_image

# 输出示例：
# ⚠️  确认要清空所有图像索引记录吗？（输入 y 确认，其他键取消）：y
# ✅ 所有图像索引记录已清空！

# 清空所有索引（论文+图像）
python main.py clear_all

# 输出示例：
# ⚠️  确认要清空所有论文和图像索引记录吗？（输入 y 确认，其他键取消）：y
# ✅ 所有索引记录（论文+图像）已清空！
```

## 配置自定义

### 1. 新增分类主题
如需添加自定义主题（如“推荐系统”“数据挖掘”）：
1. 打开 `utils/pdf_processor.py`
2. 在 `classify_paper` 函数中修改 `topic_list` 变量，添加新主题：
   ```python
   # 示例：新增"推荐系统"和"数据挖掘"
   topic_list = ["CV", "NLP", "RL", "Multimodal", "推荐系统", "数据挖掘"]
   ```
3. 保存后，新增论文时会自动识别并分类到新主题文件夹

### 2. 调整检索参数
- **修改返回结果数量**：在 `main.py` 的 `search_paper`/`search_image` 函数中，调整 `top_k` 参数（默认3）
- **调整相似度阈值**：在 `utils/db_operation.py` 中，修改检索结果的过滤阈值（默认无过滤，可添加 `if sim > 0.5` 筛选）
- **调整模型配置**：在 `models/loader.py` 中，可替换为其他轻量级模型（如 `all-MiniLM-L12-v2` 精度更高，但速度稍慢）

### 3. 自定义存储路径
- 修改 `utils/db_operation.py` 中的 `db_path` 参数，自定义向量数据库存储路径
- 修改 `main.py` 中的 `root_dir` 参数（`organize_papers` 函数），自定义论文归档路径

## 常见问题

### Q1: 首次运行速度慢/卡住？
**A**：首次运行需下载预训练模型（约500MB），速度取决于网络环境。若卡住：
1. 检查网络连接，确保能访问GitHub和PyPI
2. 国内用户可在 `pip install` 时添加清华镜像源加速：
   ```bash
   pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
   ```
3. 若模型下载失败，可手动下载模型文件并放入 `models/cache` 和 `models/clip` 目录

### Q2: 运行时提示“内存不足”？
**A**：
1. 关闭其他占用内存的程序（如浏览器、IDE等）
2. 分批处理文件（如一次处理10张图像而非100张）
3. 调整 `utils/image_processor.py` 中的图像缩放尺寸（如从224x224改为192x192）
4. 调整 `utils/pdf_processor.py` 中的PDF处理页数（如从8页改为5页）

### Q3: 分类/检索结果不准确？
**A**：
1. 新增论文时明确指定主题（如 `--topics "CV,推荐系统"`），辅助模型分类
2. 调整 `utils/pdf_processor.py` 中的分类阈值（默认0.3，可提高到0.4~0.5）
3. 增加PDF文本提取长度（修改 `extract_text` 函数中的 `text[:3000]` 为更长长度）
4. 更换更精准的模型（如将 `all-MiniLM-L6-v2` 改为 `all-MiniLM-L12-v2`）

### Q4: 支持扫描版PDF吗？
**A**：当前版本仅支持可复制文本的PDF。若需处理扫描版PDF（图片类PDF），需额外安装OCR工具：
```bash
# 安装OCR依赖（仅支持Windows/Linux）
pip install pytesseract
# Windows需额外下载Tesseract-OCR并配置环境变量：https://github.com/UB-Mannheim/tesseract/wiki
# Linux需执行：sudo apt-get install tesseract-ocr
```
之后修改 `utils/pdf_processor.py` 中的 `extract_text` 函数，添加OCR文本提取逻辑（可联系开发者获取扩展代码）。

### Q5: 如何备份/迁移数据？
**A**：所有用户数据存储在 `data/` 目录，直接复制该目录即可备份。迁移到其他设备时：
1. 在新设备安装项目依赖
2. 替换新设备项目中的 `data/` 目录为备份的 `data/` 目录
3. 运行任意命令即可自动加载原有索引

## 开发指南

### 扩展新功能
1. 在 `utils/` 目录下创建新模块（如 `video_processor.py` 支持视频管理）
2. 在 `main.py` 中添加对应的命令行接口（参考 `search_image` 函数）
3. 确保新模块与现有 `ModelLoader` 和 `VectorDB` 接口兼容
4. 更新 `README.md` 中的功能说明和命令清单

### 贡献代码
1. Fork 本仓库
2. 创建 feature 分支（`git checkout -b feature/xxx`）
3. 提交修改（`git commit -m "add xxx feature"`）
4. 推送分支（`git push origin feature/xxx`）
5. 提交 Pull Request

## 许可证

本项目基于 **MIT许可证** 开源，仅供学习、研究和非商业用途。使用时需遵守以下条款：
- 保留原作者版权声明
- 不得用于商业盈利场景
- 基于本项目二次开发需开源相同许可证

## 免责声明

本项目仅为学习交流工具，不保证数据处理的100%准确性。用户需自行验证分类结果和检索结果的可靠性，开发者不对因使用本工具造成的任何损失负责。

---

<div align="center">
  <p>✨ 让AI为您高效管理知识库，专注科研与学习核心事务 ✨</p>
  <p>如有问题或建议，欢迎提交GitHub Issue或联系开发者！</p>
</div>