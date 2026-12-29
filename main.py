from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from chatbot import chat_with_customer

app = FastAPI()

class ChatRequest(BaseModel):
    session_id : str
    message : str

@app.post("/chat")
def chat(request:ChatRequest):

    try:
        result = chat_with_customer(request.session_id,request.message)

        return result

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )