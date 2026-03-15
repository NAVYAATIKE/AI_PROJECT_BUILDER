from backend.gemini_client import generate_response
from prompts.templates import project_prompt


def generate_project(user_prompt):

    prompt = project_prompt(user_prompt)

    result = generate_response(prompt)

    return result