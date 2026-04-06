# Industry Sentiment Insight Agent 📊

基于 LLM 的实体产业舆情自动化分析系统。本项目旨在通过 AI Agent 技术，帮助品牌方从海量电商/服务评论中快速提取结构化洞察。

## ✨ 核心功能
- **多格式支持**：一键导入 CSV/Excel 原始评论数据。
- **结构化提取**：利用 DeepSeek 模型对非结构化文本进行情感分析、分类归纳。
- **智能客服建议**：根据评论内容自动生成针对性的回复策略。
- **数据导出**：支持分析结果的一键导出与二次加工。

## 🛠️ 技术栈
- **Python 3.9+**
- **Streamlit**: 构建响应式 Web UI。
- **Pydantic**: 严谨的数据模型校验。
- **DeepSeek API (OpenAI SDK)**: 提供核心 NLP 能力。
- **Pandas**: 高效的数据清洗与处理。

## 🚀 快速开始

1. 克隆仓库:
   ```bash
   git clone [https://github.com/YourName/Industry-Sentiment-Agent.git](https://github.com/YourName/Industry-Sentiment-Agent.git)
   cd Industry-Sentiment-Agent
2.安装依赖
pip install -r requirements.txt
3.启动应用
streamlit run app.py