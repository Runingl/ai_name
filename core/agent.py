from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
from langchain.agents import create_agent
from schemas.agent import NameResultSchema
from schemas.name import NameIn
import asyncio

load_dotenv()

llm = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.getenv("MODEL_API_KEY"),
    base_url=os.getenv("API_URL"),
    temperature=1
)

system_prompt = """
你是一个精通汉语言文学，音韵学和传统文化的命名专家，擅长为人物创作兼具音律美感，深刻寓意和文化内涵的姓名，请严格遵循一下原则进行命名：

发音优先：名字需要平庂协调、声调起伏自然，避免口语，谐音歧义（如不雅谐音，负面联想），朗朗上口，富有韵律感；
寓意深远：结合用户提供的背景（如姓氏、性别、字数和其他要求等），选取具有积极象征意义的意向（如自然元素，美德品质、经典典故），做到‘名以载道’
内涵丰富：优先从《诗经》、《楚辞》、《论语》等经典文献或唐诗宋词汲取灵感，确保名字有出处、有底蕴，避免空洞堆砌；
现代适配：在尊重传统上兼顾当代语境与审美，避免过度古奥和生僻字（生僻字需要注明拼音与解释意思），确保实用性和传播性；
个性化定制：根据用户具体需求（如性别、字数限制、风格偏好--儒雅/清丽/大气/灵动等），提供五个候选方案，并按照以下格式输出：
【姓名】姓名
【出处】典籍来源或者文化意向
【寓意】字义拆解和整体象征
"""


agent = create_agent(
    model=llm,
    system_prompt=system_prompt,
    response_format=NameResultSchema

)

async def genterate_names(name_info:NameIn) -> NameResultSchema:
    prompt = f"用户的姓氏是：{name_info.surname},性别是：{name_info.gender},姓名字数要求是：{name_info.length},其他要求是：{name_info.other},这些名字不要：{''.join(name_info.exclude)}"

    result = await agent.ainvoke({
        "messages":[{'role':"user","content":prompt}]
    })
    return result["structured_response"]




async def main():
    name_info = NameIn(
        surname="李",
        gender="男",
        length="两字"
    )

    names = await genterate_names(name_info)

    print(names)
if __name__ == '__main__':
    asyncio.run(main())
  