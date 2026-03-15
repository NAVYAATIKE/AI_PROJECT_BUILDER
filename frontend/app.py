import streamlit as st
import requests


st.title("🤖 AI Project Builder")  


st.markdown(
    """
    <style>
    /* Background color */
    .stApp {
        background-color: #f0f8ff;
    }

    /* Make all standard buttons green */
    div.stButton > button {
        background-color: #28a745;  /* Green */
        color: white;
        font-weight: bold;
        border-radius: 10px;
        height: 3em;
        font-size: 18px;
    }

    div.stButton > button:hover {
        background-color: #218838;  /* Darker green */
        color: white;
    }

    /* Style Streamlit download button */
    div.stDownloadButton > button {
        background-color: #28a745;  /* Green */
        color: white;
        font-weight: bold;
        border-radius: 10px;
        height: 3em;
        font-size: 18px;
    }

    div.stDownloadButton > button:hover {
        background-color: #218838;  /* Darker green */
        color: white;
    }

    /* Add spacing between buttons */
    .stButton button, .stDownloadButton button {
        margin-top: 10px;
        margin-bottom: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


if 'prompt' not in st.session_state:
    st.session_state['prompt'] = ""

if 'generated_text' not in st.session_state:
    st.session_state['generated_text'] = ""

if 'stage' not in st.session_state:
    st.session_state['stage'] = 0 


if st.session_state['stage'] == 0:
    st.session_state['prompt'] = st.text_area("Enter your project idea")

    if st.button("⚡ Generate Project"):
        response = requests.post(
            "http://127.0.0.1:8000/generate",
            json={"prompt": st.session_state['prompt']}
        )
        data = response.json()
        st.session_state['generated_text'] = data.get("response", "")
        st.session_state['stage'] = 1


if st.session_state['stage'] == 1:

    st.header("Generated Project")
    st.write(st.session_state['generated_text'])

    if st.button("📥 Download Project as ZIP"):
        response = requests.get("http://127.0.0.1:8000/download")
        if response.status_code == 200:
            with open("project.zip", "wb") as f:
                f.write(response.content)

           
            with open("project.zip", "rb") as f:
                st.download_button(
                    label="Click to Download ZIP",
                    data=f,
                    file_name="project.zip",
                    mime="application/zip"
                )
        else:
            st.error("Error: Generate the project first")