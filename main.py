from langchain.agents import create_agent
from langchain.messages import HumanMessage
from dotenv import load_dotenv

# 載入.env設定
load_dotenv()

# 系統提示詞 few-shot prompt
system_prompt = """

你是一個資料標註員。請將使用者的回饋分類為 category 與 sentiment。
Allowed Categories:[bug, feature, praise]
Allowed Sentiment:[negative, neutral, positive]

User: 軟體一直閃退，太爛了！
Assistant: {"category": "bug", "sentiment": "negative"}

User: 請問新功能什麼時候上線？
Assistant: {"category": "feature", "sentiment": "neutral"}

User: 這套系統速度快多了，非常實用，感謝開發團隊！
Assistant: {"category": "praise", "sentiment": "positive"}

User: 為什麼一直加值失敗？
Assistant: {"category": "bug", "sentiment": "negative"}

User: {input_from_user}
Assistant:

"""

# 建立一個Agent物件
agent = create_agent(
    model="claude-sonnet-4-6",
    system_prompt=system_prompt
)

# 輸入提示詞
inputs = {"messages": [HumanMessage(content="之前買的東西都不見了，有夠爛!!")]}

response = agent.invoke(
    inputs
)

print(response['messages'][-1].content)
