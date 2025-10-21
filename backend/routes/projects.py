from fastapi import APIRouter, HTTPException
from models.project import ProjectDescription, SaveProjectRequest
from utils.parser import parse_llm_response_to_project
import json
import os

# TODO: Think if a revision with LLM would be nice
# from prompt_factory import readiness_prompt
# from services.llm_service import LLMService
# TODO: move json load to utils

router = APIRouter(prefix="/api/projects", tags=["Projects"])
DATA_PATH = "backend/data/projects.json"

# system_message_prompt = readiness_prompt.system_prompt
# llm_service = LLMService(system_prompt=system_message_prompt)

@router.post("/save_description", response_model=ProjectDescription)
async def save_project_description(request: SaveProjectRequest):
    """
    Process and store description of the project localy in projects.json
    """
    llm_text = request.llm_response

    if not any(keyword.lower() in llm_text.lower() for keyword in ["título", "descripcion", "objetivos"]):
        raise HTTPException(status_code=400, detail="La respuesta del LLM no contiene una estructura válida.")

    try:
        project = parse_llm_response_to_project(llm_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al parsear la respuesta del LLM: {e}")

    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)

    projects = []
    if os.path.exists(DATA_PATH):
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            try:
                projects = json.load(f)
            except json.JSONDecodeError:
                projects = []

    projects.append(project.model_dump())

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(projects, f, indent=4, ensure_ascii=False)

    return project