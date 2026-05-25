import pyautogui
from datetime import datetime

def take_screenshot():

    try:

        file_name = datetime.now().strftime(
            "screenshot_%Y%m%d_%H%M%S.png"
        )

        screenshot = pyautogui.screenshot()

        screenshot.save(file_name)

        return f"Screenshot saved as {file_name}"

    except:

        return "Unable to take screenshot."