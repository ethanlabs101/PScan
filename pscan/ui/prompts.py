## --- prompts.py ---

import sys

from ui.color import Theme
from ui.messages import Text
from scan.pingpong import ping

def goodbyeMessage():
    print(Text.messages_goodbye())
    sys.exit()

def infoPrompt(cflag):
    host = input(Text.messages_enter_ip())
    ping(host, cflag)

def continueMessage():
    while True:
        question = input(Text.messages_continue()).lower()
        if question == "y":
            return
        elif question == "n":
            goodbyeMessage()
        else:
            print(Text.messages_invalid())
