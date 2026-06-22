from langchain.agents import create_agent
from langchain.messages import HumanMessage
from pprint import pprint
from dotenv import load_dotenv

# 載入.env設定
load_dotenv()

# 建立一個Agent物件
agent = create_agent(model="claude-sonnet-4-6")

# 輸入提示詞
response = agent.invoke(
    {"messages": [HumanMessage(content="say 'hello world' only")]}
)

# 印出回應訊息
pprint(response)
# 印出回應物件
print(response['messages'][-1].content)
