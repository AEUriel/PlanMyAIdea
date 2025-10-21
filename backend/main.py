from fastapi import FastAPI
from routes import ideation, mvp, projects

app = FastAPI(title="LLM Backend API")

app.include_router(ideation.router)
app.include_router(projects.router)

@app.get("/")
def root():
    return {"message": "We are live 🚀"}
