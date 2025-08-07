import google.generativeai as genai

# Replace this with your actual Gemini API key
API_KEY = "AIzaSyABNBcTo_Aualy0CGwcDNHHEqAd7Ox9lfw"

# Configure API
genai.configure(api_key=API_KEY)

# Use a valid free model (e.g., gemini-1.5-flash)
model = genai.GenerativeModel(model_name="models/gemini-1.5-flash")

print("🤖 Gemini Chatbot (type 'exit' to quit)\n")

while True:
    prompt = input("You: ")
    
    if prompt.lower() in ['exit', 'quit']:
        print("Bot: Bye!")
        break

    try:
        response = model.generate_content(prompt)
        print("Bot:", response.text)
    except Exception as e:
        print("Error:", e)
