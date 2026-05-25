import webbrowser
import datetime
import pywhatkit

from assistant import speak, take_command
from ai_chat import ask_ai
from weather import get_weather
from news import get_news
from notes import save_note, read_notes

# Main Command Function
def run_command(command):

    # Hello
    if "hello" in command:

        speak("Hello Syam")

    # How are you
    elif "how are you" in command or "how r u" in command:

        speak("I am fine")

    # Name
    elif "your name" in command:

        speak("My name is Joe")

    # Open YouTube
    elif "open youtube" in command:

        speak("Opening YouTube")

        webbrowser.open("https://www.youtube.com")

    # Open Google
    elif "open google" in command:

        speak("Opening Google")

        webbrowser.open("https://www.google.com")

    # Tell Time
    elif "time" in command:

        current_time = datetime.datetime.now().strftime("%I:%M %p")

        speak("The time is " + current_time)

    # Play Song on YouTube
    elif "play" in command:

        song = command.replace("play", "")

        speak("Playing " + song)

        pywhatkit.playonyt(song)

    # Weather Feature
    elif "weather" in command:

        speak("Tell me the city name")

        city = take_command()

        weather_report = get_weather(city)

        print(weather_report)

        speak(weather_report)

      # News Feature

    elif "news" in command:

        from news import get_news

        speak("Here are the latest news headlines")

        get_news()

      # Save Note
    elif "save note" in command:

        speak("What should I write?")

        note = input("Enter note: ")

        save_note(note)


    # Read Notes
    elif "read notes" in command:

        read_notes()

    # Exit Assistant
    elif "stop" in command or "exit" in command:

        speak("Goodbye Syam")

        exit()

    # AI Chatbot
    else:

        speak("Let me think")
        answer = ask_ai("Reply in 2 short lines only: " + command)

        print(answer)

        speak(answer)

      
 