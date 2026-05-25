from assistant import speak, take_command
from command import run_command

speak("Hello Syam, I am Joe. Your AI assistant is ready.")

while True:

    command = take_command()

    if command != "":

        run_command(command)