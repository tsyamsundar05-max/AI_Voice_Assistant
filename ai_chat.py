import google.generativeai as genai

genai.configure(
    api_key="AIzaSyAf01YUUuAetd3cMwi7cWSC_bvbvXSgRfsYOUR_API_KEY"
)

model = genai.GenerativeModel("gemini-1.5-flash")


def ask_ai(question):

    try:

        response = model.generate_content(question)

        return response.text

    except Exception as e:

        print(e)

        return (
            "Sorry Syam, AI is not responding right now."
        )