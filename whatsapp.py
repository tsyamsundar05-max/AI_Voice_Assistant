import pywhatkit as kit
import pyautogui
import time
from datetime import datetime


def send_whatsapp_message(phone, message):

    now = datetime.now()

    hour = now.hour
    minute = now.minute + 1

    # Open WhatsApp Web
    kit.sendwhatmsg(
        phone,
        message,
        hour,
        minute,
        wait_time=15,
        tab_close=True,
        close_time=3
    )

    # Wait for message box
    time.sleep(20)

    # Press Enter automatically
    pyautogui.press("enter")

    return "Message sent successfully!"