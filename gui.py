import customtkinter as ctk
import threading
from tkinter import END
from PIL import Image
import webbrowser
import datetime
import requests

from assistant import take_command, speak
from ai_chat import ask_ai
from whatsapp import send_whatsapp_message
from screenshot import take_screenshot
from calculator import calculate

# ---------------- APP SETTINGS ---------------- #

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- WINDOW ---------------- #

app = ctk.CTk()

app.geometry("900x600")
app.title("Joe AI Assistant")

# ---------------- BACKGROUND IMAGE ---------------- #

bg_image = ctk.CTkImage(
    light_image=Image.open("images/background.png"),
    dark_image=Image.open("images/background.png"),
    size=(900, 600)
)

bg_label = ctk.CTkLabel(
    app,
    image=bg_image,
    text=""
)

bg_label.place(
    x=0,
    y=0,
    relwidth=1,
    relheight=1
)

# ---------------- MAIN FRAME ---------------- #

main_frame = ctk.CTkFrame(
    app,
    fg_color="#000000",
    corner_radius=20
)

main_frame.pack(
    padx=40,
    pady=30,
    fill="both",
    expand=True
)

# ---------------- LOGO ---------------- #

logo_image = ctk.CTkImage(
    light_image=Image.open("images/logo.png"),
    dark_image=Image.open("images/logo.png"),
    size=(80, 80)
)

logo_label = ctk.CTkLabel(
    main_frame,
    image=logo_image,
    text=""
)

logo_label.pack(pady=(15, 5))

# ---------------- TITLE ---------------- #

title = ctk.CTkLabel(
    main_frame,
    text="Joe AI Assistant",
    font=("Arial", 32, "bold")
)

title.pack(pady=5)

# ---------------- STATUS LABEL ---------------- #

status_label = ctk.CTkLabel(
    main_frame,
    text="✅ Ready",
    font=("Arial", 16)
)

status_label.pack(pady=10)

# ---------------- CHAT BOX ---------------- #

chat_box = ctk.CTkTextbox(
    main_frame,
    width=700,
    height=350,
    font=("Arial", 15),
    corner_radius=15,
    fg_color="#111111"
)

chat_box.pack(pady=15)

chat_box.insert(
    "end",
    "Joe: Hello Syam! I am ready.\n\n"
)

# ---------------- INPUT BOX ---------------- #

entry = ctk.CTkEntry(
    main_frame,
    width=500,
    height=40,
    placeholder_text="Type your message..."
)

entry.pack(pady=10)

# ---------------- PROCESS COMMAND FUNCTION ---------------- #

def process_command(message):

    message = message.lower()

    # ---------------- SCREENSHOT ---------------- #

    if "screenshot" in message:

        result = take_screenshot()

        return result

    # ---------------- WHATSAPP ---------------- #

    if "send whatsapp" in message:

        result = send_whatsapp_message(
            "+919876543210",
            "Hello from Joe AI Assistant!"
        )

        return result

    # ---------------- CALCULATOR ---------------- #

    if "calculate" in message:

        expression = message.replace(
            "calculate",
            ""
        )

        answer = calculate(expression)

        return answer

    # ---------------- OPEN GOOGLE ---------------- #

    if "open google" in message:

        webbrowser.open(
            "https://www.google.com"
        )

        return "Opening Google"

    # ---------------- OPEN YOUTUBE ---------------- #

    if "open youtube" in message:

        webbrowser.open(
            "https://www.youtube.com"
        )

        return "Opening YouTube"

    # ---------------- TIME ---------------- #

    if "time" in message:

        current_time = datetime.datetime.now().strftime(
            "%I:%M %p"
        )

        return f"The time is {current_time}"

    # ---------------- TEMPERATURE ---------------- #

    if "temperature" in message:

        try:

            weather = requests.get(
                "https://wttr.in/?format=3"
            ).text

            return weather

        except:

            return "Unable to get temperature"

    # ---------------- NEWS ---------------- #

    if "news" in message:

        return (
            "Sorry Syam, "
            "news feature is not ready yet."
        )

    # ---------------- AI RESPONSE ---------------- #

    try:

        ai_reply = ask_ai(message)

        if ai_reply is None or ai_reply == "":

            return (
                "AI is busy now. "
                "Please try again."
            )

        return ai_reply

    except:

        return (
            "Sorry Syam, "
            "AI is not responding right now."
        )

# ---------------- SEND FUNCTION ---------------- #

def send_message():

    user_message = entry.get()

    if user_message == "":
        return

    # Show User Message
    chat_box.insert(
        "end",
        "You: " + user_message + "\n\n"
    )

    # Clear Entry
    entry.delete(0, END)

    # Status
    status_label.configure(
        text="🤖 Joe is thinking..."
    )

    # Get Response
    answer = process_command(user_message)

    # Show Response
    chat_box.insert(
        "end",
        "Joe: " + answer + "\n\n"
    )

    # Speak
    speak(answer)

    # Scroll
    chat_box.see("end")

    # Ready
    status_label.configure(
        text="✅ Ready"
    )

# ---------------- MIC FUNCTION ---------------- #

def mic_message():

    status_label.configure(
        text="🎤 Listening..."
    )

    app.update()

    command = take_command()

    if command == "":

        status_label.configure(
            text="❌ Could not hear"
        )

        return

    # Show Voice Command
    chat_box.insert(
        "end",
        "You: " + command + "\n\n"
    )

    # Status
    status_label.configure(
        text="🤖 Joe is thinking..."
    )

    app.update()

    # Process Command
    answer = process_command(command)

    # Show Answer
    chat_box.insert(
        "end",
        "Joe: " + answer + "\n\n"
    )

    # Speak
    speak(answer)

    # Scroll
    chat_box.see("end")

    # Ready
    status_label.configure(
        text="✅ Ready"
    )

# ---------------- BUTTON FRAME ---------------- #

button_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

button_frame.pack(pady=15)

# ---------------- SEND BUTTON ---------------- #

send_button = ctk.CTkButton(
    button_frame,
    text="Send",
    width=130,
    command=lambda: threading.Thread(
        target=send_message
    ).start()
)

send_button.grid(
    row=0,
    column=0,
    padx=10
)

# ---------------- MIC BUTTON ---------------- #

mic_button = ctk.CTkButton(
    button_frame,
    text="🎤 Mic",
    width=130,
    height=40,
    command=lambda: threading.Thread(
        target=mic_message
    ).start()
)

mic_button.grid(
    row=0,
    column=1,
    padx=10
)

# ---------------- ENTER KEY ---------------- #

app.bind(
    "<Return>",
    lambda event: threading.Thread(
        target=send_message
    ).start()
)

# ---------------- RUN APP ---------------- #

app.mainloop() 