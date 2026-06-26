from langchain.agents import create_agent
from langchain.messages import HumanMessage
from dotenv import load_dotenv

# 載入.env設定
load_dotenv()

# 系統提示詞 structured prompt
system_prompt = """

你是一個資料標註員。你的任務是分析使用者提供的文本並根據以下結構進行分類，請保持完全相同的輸出結構：

Label: 主分類 (e.g., 主旨)
Confidence: 你的判斷信心程度百分比 (0-100%)
Reasoning: 簡單一兩句話說明你選擇使用這個Label的原因
Keywords: 文本中以逗號分隔3-5個關鍵字

"""

# 建立一個Agent物件
agent = create_agent(
    model="claude-sonnet-4-6",
    system_prompt=system_prompt
)

# 輸入提示詞
inputs = {"messages": [HumanMessage(content="很感謝你們那麼快發貨，且兩天就收到貨物了，日後會繼續使用你們的服務並推薦給其他人，謝謝")]}

response = agent.invoke(
    inputs
)

print(response['messages'][-1].content)
