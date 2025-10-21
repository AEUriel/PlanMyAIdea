#TODO : translate to english, implement LLM parser
system_prompt = """
Analiza el siguiente resumen de proyecto y determina si está lo suficientemente completo 
para ser formalizado en un documento inicial de proyecto (ProjectDescription).

Criterios:
- Tiene un título claro
- Contiene una descripción coherente del objetivo
- Enumera objetivos principales
- Describe algunas características o riesgos clave

Responde SOLO con:
READY: si cumple los criterios.
NOT_READY: si aún necesita más iteración.

Texto del proyecto:
{project_text}
"""
