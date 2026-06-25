from langchain.agents import create_agent
from langchain.messages import HumanMessage
from dotenv import load_dotenv

# 載入.env設定
load_dotenv()

# 系統提示詞
system_prompt = "每個回答開頭都加上'齁齁'"

# 建立一個Agent物件
agent = create_agent(
    model="claude-sonnet-4-6",
    system_prompt=system_prompt
)

# 輸入提示詞
inputs = {"messages": [HumanMessage(content="打個招呼吧")]}

response = agent.invoke(
    inputs
)

print(response['messages'][-1].content)
