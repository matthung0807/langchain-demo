from langchain.agents import create_agent
from langchain.messages import HumanMessage
from dotenv import load_dotenv

# 載入.env設定
load_dotenv()

# 建立一個Agent物件
agent = create_agent(model="claude-sonnet-4-6")

# 輸入提示詞
inputs = {"messages": [HumanMessage(content="1000字內說明胰島素與糖尿病的關係")]}

# 調用stream陸續取得回應token
for token, metadata in agent.stream(
    inputs,
    stream_mode="messages"
):
    # token是包含部分內容的訊息片段
    if token.content:  # 檢查是否有內容
        print(token.content, end="", flush=True)  # 印出token內容
