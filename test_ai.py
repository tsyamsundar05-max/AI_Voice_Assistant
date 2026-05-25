from google import genai

client = genai.Client(api_key="AIzaSyAf01YUUuAetd3cMwi7cWSC_bvbvXSgRfs")

# Generate AI Response
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="What is artificial intelligence?"
)

# Print Result
print(response.text)