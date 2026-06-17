from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv() # 載入.env設定


model = init_chat_model("claude-sonnet-4-6") # 建立一個語言模型物件

response = model.invoke("say 'hello world' only") # 給模型的提示詞

print(response.content) # 印出模型回應訊息
