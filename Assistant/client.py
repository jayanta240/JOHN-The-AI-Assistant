import google.generativeai as genai

genai.configure(api_key="AIzaSyAjAIolIop3z9s1LqK33Uu-sZVQKWghehs")

model = genai.GenerativeModel('gemini-2.5-flash')

response = model.generate_content("You are a virtual assistant named john skilled in general tasks like Alexa and Google Cloud. Give short responses please")

print(response.text)
