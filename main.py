from langchain.agents import create_agent
from langchain.messages import HumanMessage
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# 載入.env設定
load_dotenv()

# 定義一個類別，作為模型回應的輸出結構
class Classify(BaseModel):
    label: str = Field(description="主分類")
    confidence: int = Field(description="信心度 (0-100%)", ge=0, le=100)
    reasoning: str = Field(description="簡短原因")
    keywords: str = Field(description="3-5個關鍵字，以逗號分隔")


# 系統提示詞
system_prompt = """
你是一個資料標註員。你的任務是分析使用者提供的文本並分類：
"""

# 建立一個Agent物件
agent = create_agent(
    model="claude-sonnet-4-6",
    system_prompt=system_prompt,
    response_format=Classify
)

# 輸入提示詞
inputs = {"messages": [HumanMessage(
    content="很感謝你們那麼快發貨，且兩天就收到貨物了，日後會繼續使用你們的服務並推薦給其他人，謝謝")]}

response = agent.invoke(
    inputs
)

classify = response["structured_response"]
print(classify)
