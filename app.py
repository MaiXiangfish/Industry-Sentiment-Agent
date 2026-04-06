import streamlit as st
import pandas as pd
import os
from sentiment_agent import CommentInsight
from openai import OpenAI

os.environ["http_proxy"] = ""
os.environ["https_proxy"] = ""
os.environ["ALL_PROXY"] = ""

st.set_page_config(page_title="批量分析版", layout="wide")
st.title("📂 批量舆情自动化分析 Agent")

uploaded_file = st.file_uploader("第一步：上传评论文件 (CSV/XLSX)", type=["csv", "xlsx"])

if uploaded_file:
    df_input = pd.read_csv(uploaded_file) if uploaded_file.name.endswith('.csv') else pd.read_excel(uploaded_file)
    st.write("📊 数据预览：", df_input.head(5))
    column_name = st.selectbox("第二步：选择评论列", df_input.columns)

    if st.button("🚀 启动批量分析", type="primary"):
        api_key = os.environ.get("DEEPSEEK_API_KEY")
        client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com/v1")
        
        results = []
        bar = st.progress(0)
        # 去掉 .head(10)，直接用整个 df_input
        test_df = df_input
        
        for i, (idx, row) in enumerate(test_df.iterrows()):
            content = str(row[column_name])
            st.write(f"正在分析第 {i+1} 条: {content[:15]}...")
            
            res = client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": """你必须输出 JSON。
                    严格遵守标签选择，绝对禁止输出英文：
                    1. sentiment: 只能选 [积极, 中性, 消极]
                    2. category: 只能选 [产品质量, 物流时效, 售后服务, 价格偏好, 其他]
                    3. summary: 一句话总结
                    4. suggested_reply: 回复建议
                    如果你输出 'negative' 或 'quality_issue'，系统会崩溃。必须用中文！"""},
                    {"role": "user", "content": content}
                ],
                response_format={"type": "json_object"}
            )
            
            # --- 增加容错处理：即使一条崩了，也不影响后面的运行 ---
            try:
                raw_content = res.choices[0].message.content
                data = CommentInsight.model_validate_json(raw_content)
                results.append(data.model_dump())
            except Exception as e:
                st.warning(f"⚠️ 第 {i+1} 条 AI 没听话，正在用默认值填充...")
                results.append({
                    "sentiment": "中性", 
                    "category": "其他", 
                    "summary": "分析格式错误", 
                    "suggested_reply": "请手动核对"
                })
            
            bar.progress((i + 1) / len(test_df))
        
        # 合并展示
        df_result = pd.concat([test_df.reset_index(drop=True), pd.DataFrame(results)], axis=1)
        st.success("✅ 批量分析完成！")
        st.table(df_result)
        
        csv = df_result.to_csv(index=False, encoding='utf-8-sig').encode('utf-8-sig')
        st.download_button("📥 下载完整报告", data=csv, file_name="report.csv")