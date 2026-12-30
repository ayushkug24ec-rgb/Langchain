from typing import TypedDict
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI()

class review(TypeDict):
    summary: str
    sentiment: str
    
structured_model = model.with_structured_output(review)

result = structured_model.invoke("""I recently purchased a pair of wireless headphones after seeing several positive reviews online. The sound quality is excellent, especially for music with heavy bass, and the noise cancellation works surprisingly well for the price. The headphones are also comfortable enough to wear for a few hours without any major discomfort. However, the battery life is disappointing. The company claims around 30 hours, but I usually get only 20-22 hours on a full charge. I also experienced occasional Bluetooth disconnections while using them with my laptop, which became annoying during meetings. The mobile app is simple and easy to use, although it doesn't offer many customization options. Overall, I'm fairly satisfied with the purchase because the sound quality and noise cancellation are great, but the battery and connectivity issues prevent me from giving it a perfect rating. I would probably give it 4 out of 5 stars and recommend it to someone who prioritizes audio quality over battery life.""")