from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

# 載入.env設定
load_dotenv()

# 建立一個語言模型物件（此處使用 ChatAnthropic 類別進行類別實例化）
model = ChatAnthropic(
    model="claude-sonnet-4-6"
)

# 輸入提示詞
response = model.invoke("say 'hello world' only")

# 印出模型回應訊息
print(response.content)
