from fastapi import FastAPI
from pydantic import BaseModel
from backend.generator import generate_project
from fastapi.responses import FileResponse
import os
import zipfile

app = FastAPI()


generated_result = None


class PromptRequest(BaseModel):
    prompt: str


@app.post("/generate")
def generate(req: PromptRequest):
    """
    Generate project content using AI
    """
    global generated_result
    generated_result = generate_project(req.prompt)
    return {"response": generated_result}


@app.get("/download")
def download():
    """
    Download last generated project as ZIP
    """
    global generated_result

    if generated_result is None:
        return {"error": "Generate a project first"}

    folder = "generated_projects"
    os.makedirs(folder, exist_ok=True)

   
    file_path = os.path.join(folder, "project.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(generated_result)

   
    zip_path = os.path.join(folder, "project.zip")
    with zipfile.ZipFile(zip_path, "w") as zipf:
        zipf.write(file_path, "project.txt")

    return FileResponse(zip_path, filename="project.zip")