from dotenv import load_dotenv
import os
from pathlib import Path

# Load .env from the langchain root folder
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

token = os.getenv("HF_TOKEN")

print("Token loaded:", token is not None)

from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace

llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-120b",
    task="text-generation",
    huggingfacehub_api_token=token
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("Where is the capital of India?")

print(result.content)





# from dotenv import load_dotenv
# import os

# load_dotenv(
#     dotenv_path=r"C:\Users\ASUS\Desktop\langchain\.env"
# )

# token = os.getenv("HF_TOKEN")

# print("Token loaded:", token is not None)