# TODO: Fix this thing, made all in english
import re
from models.project import ProjectDescription, Objective, Feature, Risk

def parse_llm_response_to_project(llm_text: str) -> ProjectDescription:
    """
    Parse the structured text output from the LLM into a ProjectDescription object.
    """
    def extract_section(pattern, text):
        match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
        return match.group(1).strip() if match else ""

    title = extract_section(r"T[ií]tulo:\s*(.*)", llm_text)
    description = extract_section(r"Descripci[oó]n refinada:\s*(.*?)\n(?:Objetivos|Características|Riesgos)", llm_text)
    
    objectives = re.findall(r"-\s*(.*)", extract_section(r"Objetivos principales:\s*(.*?)\n(?:Características|Riesgos)", llm_text))
    features = re.findall(r"-\s*(.*)", extract_section(r"Características clave:\s*(.*?)\n(?:Riesgos|$)", llm_text))
    risks = re.findall(r"-\s*(.*)", extract_section(r"Riesgos o desafíos:\s*(.*)", llm_text))

    return ProjectDescription(
        title=title,
        refined_description=description,
        main_objectives=[Objective(title=o) for o in objectives],
        key_features=[Feature(name=f) for f in features],
        risks=[Risk(description=r) for r in risks],
    )
