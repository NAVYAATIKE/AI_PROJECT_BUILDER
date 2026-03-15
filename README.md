# 🤖 AI Project Builder

An AI-powered application that automatically generates **complete software project templates** from a simple prompt.
Users can enter a project idea and the system will generate:

* Project Architecture
* Folder Structure
* Backend Code
* Frontend Code
* Documentation
* Setup Instructions

The generated content can also be **downloaded as a ZIP file**, making it easy to start development instantly.



# 🚀 Features

* Generate complete project structure using AI
* AI-generated backend and frontend code
* Automatic documentation and setup instructions
* Download generated project as ZIP
* Interactive UI built with Streamlit
* Fast backend API using FastAPI
* Clean and simple workflow



# 🏗️ Project Architecture

AI_Project_Builder
│
├── backend
│   ├── main.py
│   └── generator.py
│
├── frontend
│   └── app.py
│
├── generated_projects
│
├── requirements.txt
└── README.md




# ⚙️ Technologies Used

* Python
* FastAPI
* Streamlit
* Google Gemini AI
* Requests
* Pydantic
* Zipfile



# 🔄 Project Workflow

1. User enters a **project idea** in the Streamlit interface.
2. The prompt is sent to the **FastAPI backend**.
3. Backend calls the **Gemini AI model** to generate the project content.
4. The generated project details are displayed in the UI.
5. User can **download the generated project as a ZIP file**.



# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/ai-project-builder.git
cd ai-project-builder


Install dependencies:

```bash
pip install -r requirements.txt




# ▶️ Running the Project

Start the **FastAPI backend**:

```bash
uvicorn backend.main:app --reload
```

Start the **Streamlit frontend**:

```bash
streamlit run frontend/app.py
```

Open the application in your browser:


http://localhost:8501
```


# 💡 Example Prompt


Build a REST API for a Todo application using Python.


The AI will generate:

* Project architecture
* Folder structure
* Backend API code
* Frontend code
* Documentation
* Setup instructions



# 📥 Download Feature

After generating the project:

1. Click **Download Project as ZIP**
2. The system packages the generated content
3. The project is downloaded instantly



# 🎯 Use Cases

* Rapid project prototyping
* Learning full-stack development
* AI-assisted code generation
* Developer productivity tools



# 📌 Future Improvements

* Generate multiple files instead of a single text output
* Support multiple AI models
* Add code syntax highlighting
* Deploy the application on cloud

# Screenshots
--------Backend--------



# 👨‍💻 Author

Developed by **Navya Atike**

⭐ If you found this project helpful, consider **starring the repository**.



![alt text](<Screenshot 2026-03-15 102029-1.png>)


