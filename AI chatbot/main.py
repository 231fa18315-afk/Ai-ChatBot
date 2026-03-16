from fastapi import FastAPI
from database import collection
from groq import Groq

app = FastAPI()

# add your Groq API key
client = Groq(api_key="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")
@app.get("/")
def home():
    return {"message": "AI Chatbot API running"}

@app.post("/chat")
def chat(message: str):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": message}
            ]
        )

        ai_response = response.choices[0].message.content

        # store in MongoDB
        data = {
            "user_message": message,
            "ai_response": ai_response
        }

        collection.insert_one(data)

        return {"response": ai_response}

    except Exception as e:
        return {"error": str(e)}