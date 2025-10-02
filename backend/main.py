from fastapi import FastAPI
from routes import chat

app = FastAPI(title="LLM Backend API")

# Incluir el router del chat
app.include_router(chat.router, prefix="/api", tags=["Chat"])

@app.get("/")
def root():
    return {"message": "We are live 🚀"}
