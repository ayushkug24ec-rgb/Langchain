import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model = "gemini-3.8-flash",
    google_api_key = os.getenv("GOOGLE_GEMINI_TOKEN"),
    temperature = 0.3
)

# generate prompt
prompt = PromptTemplate(
    template="Write a summary for the following poem - \n {poem}",
    input_variables=['poem']
)

parser = StrOutputParser()


loader = TextLoader("cricket_poem.txt")
docs = loader.load()
# print(type(docs))
# print("Document loaded successfully...")
# print(docs[0].page_content)
# print(docs[0].metadata)

chain = prompt | llm | parser
result = chain.invoke({'poem' : docs[0].page_content})

print("Gemini response generated successfully!")
print(result)