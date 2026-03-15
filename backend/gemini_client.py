import google.generativeai as genai



genai.configure(api_key="API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_response(prompt):

    response = model.generate_content(prompt)

    return response.text
