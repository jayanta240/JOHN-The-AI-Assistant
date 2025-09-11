import google.generativeai as genai

# Configure the API key
genai.configure(api_key="AIzaSyAjAIolIop3z9s1LqK33Uu-sZVQKWghehs")

# Create a model instance
model = genai.GenerativeModel('gemini-2.5-flash')

# Generate content
response = model.generate_content("You are a virtual assistant named john skilled in general tasks like Alexa and Google Cloud. Give short responses please")

# Print the response text
print(response.text)