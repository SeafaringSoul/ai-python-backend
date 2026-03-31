from openai import OpenAI
from app.core.config import settings
from app.core.logger import logger
import json

client = OpenAI(api_key=settings.OPENAI_API_KEY)

TAXONOMY_CATEGORIES = [
    "AI/ML", "Business", "Technology", "Science",
    "Health", "Finance", "Culture", "Education", "Other"
]


def generate_news_summary(title: str, content: str) -> dict:
    system_prompt = f"""你是一个精确的文本标注引擎。
给定一篇新闻文章，只返回 JSON，包含：
- category：从 {TAXONOMY_CATEGORIES} 中选一个
- tags：3-7 个关键词标签列表
- entities：关键人名/公司/产品列表，每个有 name 和 type 字段
- English summary：100 字以内英文摘要
- Chinese summary：对应中文摘要
规则：只返回合法 JSON，不要 markdown，不要解释。"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"标题：{title}\n\n内容：{content[:3000]}"}
            ],
            temperature=0.2,
            max_tokens=512,
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        logger.error(f"News summary failed: {str(e)}")
        return {}


def generate_paper_summary(title: str, abstract: str) -> dict:
    system_prompt = """你是一个学术论文标注引擎。
给定一篇论文摘要，只返回 JSON，包含：
- tags：3-7 个关键词标签列表
- English summary：2-3 句通俗英文，概括论文解决什么问题、用什么方法、得到什么结论
- Chinese summary：对应中文版本
规则：只返回合法 JSON，不要 markdown，不要解释。"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"标题：{title}\n\n摘要：{abstract[:4000]}"}
            ],
            temperature=0.2,
            max_tokens=512,
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        logger.error(f"Paper summary failed: {str(e)}")
        return {}
