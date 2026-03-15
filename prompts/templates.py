def project_prompt(user_prompt):

    prompt = f"""
You are an expert software architect and senior developer.

A user wants to build this project:

{user_prompt}

Explain and generate the project step by step like a professor teaching a student.

Follow EXACTLY this format:

Step 1 — Project Architecture
Explain the architecture clearly.

Step 2 — Folder Structure
Show the project folder structure.

Step 3 — Backend Code
Provide backend code.

Step 4 — Frontend Code
Provide frontend code.

Step 5 — Requirements
Provide requirements.txt dependencies.

Step 6 — Setup Instructions
Explain how to run the project step by step.

Step 7 — Documentation
Provide short project documentation.

Make the answer clear and structured with headings.
"""

    return prompt