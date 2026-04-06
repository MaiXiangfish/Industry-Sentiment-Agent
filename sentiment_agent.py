import os
from typing import Literal
from pydantic import BaseModel, Field

# 彻底断开代理，防止 403 报错
os.environ["http_proxy"] = ""
os.environ["https_proxy"] = ""
os.environ["ALL_PROXY"] = ""

class CommentInsight(BaseModel):
    sentiment: Literal["积极", "中性", "消极"] = Field(description="情感极性")
    category: Literal["产品质量", "物流时效", "售后服务", "价格偏好", "其他"] = Field(description="类别")
    summary: str = Field(description="概括")
    suggested_reply: str = Field(description="建议")

INPUT_TEXTS = ["物流太慢了！", "衣服面料舒服", "客服态度极差"]