import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()

def speak(text):

    try:

        print("Assistant:", text)

        engine.stop()

        engine.say(text)

        engine.runAndWait()

    except:

        print("Voice error")


def take_command():

    recognizer = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

        try:

            print("Recognizing...")

            command = recognizer.recognize_google(audio)

            print("You said:", command)

            return command.lower()

        except sr.UnknownValueError:

            speak("Sorry, I could not understand.")

            return ""

        except sr.RequestError:

            speak("Internet connection problem.")

            return ""

    except OSError:

        speak("Microphone not found.")

        return ""

    except:

        speak("Voice system error.")

        return ""  