from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model = 'gemini-1.5-pro')

result = model.invoke('What is the capital in India.')

print(result.content)

## It will not work because gemini does not provide free api key
## This code is just to show that langchain provide same format of code to communicate with other LLMs