import json, os
from backend.models.project import ProjectDescription

def save_project(project: ProjectDescription, path="data/projects.json"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        with open(path, "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []

    data.append(project.model_dump())
    with open(path, "w") as f:
        json.dump(data, f, indent=4)
