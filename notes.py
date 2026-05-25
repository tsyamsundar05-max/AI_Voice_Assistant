from assistant import speak

# Save Note
def save_note(note):

    with open("notes.txt", "a") as file:

        file.write(note + "\n")

    speak("Note saved successfully")


# Read Notes
def read_notes():

    try:

        with open("notes.txt", "r") as file:

            notes = file.readlines()

        if len(notes) == 0:

            speak("You have no notes")

        else:

            speak("Reading your notes")

            for note in notes:

                print(note)

                speak(note)

    except FileNotFoundError:

        speak("No notes file found")