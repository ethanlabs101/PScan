## -- op.py --

from ui.prompts import infoPrompt, continueMessage

def optionOne():
    cflag = True
    infoPrompt(cflag)
    continueMessage()

def optionTwo():
    cflag = False
    infoPrompt(cflag)
    continueMessage()
