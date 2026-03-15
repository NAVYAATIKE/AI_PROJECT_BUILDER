# 🤖 AI Project Builder

An AI-powered application that automatically generates **complete software project templates** from a simple prompt.
Users can describe a project idea, and the system generates **project architecture, folder structure, backend code, frontend code, documentation, and setup instructions** instantly.

This project demonstrates the integration of **Generative AI with a full-stack Python application** using **FastAPI** and **Streamlit**.

---

## 🚀 Features

* Generate complete software projects from a simple prompt
* AI-generated:

  * Project Architecture
  * Folder Structure
  * Backend Code
  * Frontend Code
  * Documentation
  * Setup Instructions
* Interactive UI for entering project ideas
* Download generated project as a **ZIP file**
* Clean and simple workflow

---

## 🛠️ Tech Stack

* **Python**
* **FastAPI** – Backend API
* **Streamlit** – Frontend UI
* **Google Gemini AI** – Project generation
* **Pydantic** – Request validation
* **Requests** – API communication
* **Zipfile & OS** – File generation and download

---

## 📁 Project Structure

```
ai-project-builder/
│
├── backend/
│   ├── main.py
│   ├── generator.py
│
├── frontend/
│   ├── app.py
│
├── generated_projects/
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/ai-project-builder.git
cd ai-project-builder
```

### 2️⃣ Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
```

Activate environment:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

### Start the FastAPI Backend

```bash
uvicorn backend.main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

---

### Start the Streamlit Frontend

Open a new terminal and run:

```bash
streamlit run frontend/app.py
```

Frontend will open at:

```
http://localhost:8501
```

---

## 💡 How It Works

1. User enters a **project idea** in the Streamlit interface
2. Frontend sends the prompt to the **FastAPI backend**
3. Backend uses **Google Gemini AI** to generate project content
4. Generated project details are displayed in the UI
5. User can **download the generated project as a ZIP file**

---

## 📌 Example Prompt

```
Build a REST API for a todo application using Python and FastAPI
```

The AI will generate:

* Project Architecture
* Folder Structure
* Backend Code
* Frontend Code
* Documentation
* Setup Instructions

---

## 🎯 Future Improvements

* Generate **multiple files instead of a single text output**
* Support **multiple AI models**
* Add **syntax-highlighted code blocks**
* Deploy the application to **cloud platforms**

---

## 
-------Backend----------
![alt text](<Screenshot 2026-03-15 102010.png>)
![alt text](<Screenshot 2026-03-15 102029.png>)
![alt text](<Screenshot 2026-03-15 102048.png>)
--------Frontend---------
![alt text](<Screenshot 2026-03-15 101537.png>)
![alt text](<Screenshot 2026-03-15 101746.png>)
![alt text](<Screenshot 2026-03-15 101757.png>)
![alt text](<Screenshot 2026-03-15 101804.png>)
![alt text](<Screenshot 2026-03-15 101814.png>)
![alt text](<Screenshot 2026-03-15 101826.png>)
![alt text](<Screenshot 2026-03-15 101837.png>)
![alt text](<Screenshot 2026-03-15 101915.png>)
![alt text](<Screenshot 2026-03-15 101957.png>)



## 👨‍💻 Author

**Navya Atike**

AI & Python Enthusiast focused on building **AI-powered developer tools and full-stack applications**.

---

## ⭐ If you found this project useful, consider giving it a star!
