import google.generativeai as genai



genai.configure(api_key="AIzaSyC86t-6Jr8jqEmVxMfXGgReA4tWWIYW_Ag")

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_response(prompt):

    response = model.generate_content(prompt)

    return response.text
