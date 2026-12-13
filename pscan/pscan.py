## --  pscan.py  --
# -- pscan v3.0.0 --

from ui.banner import pbanner, hbanner, abanner, vbanner
from ui.messages import Text
from ui.prompts import goodbyeMessage

from options.op import optionOne, optionTwo

def returnTo():
    input(Text.mainmenu_return_to_menu())

def mainMenu():
    while True:
        pbanner()
        try:
            prompted = input(Text.mainmenu_prompt())
            if prompted == "--help":
                hbanner()
                returnTo()
                continue
            elif prompted == "--about":
                abanner()
                returnTo()
                continue
            elif prompted == "--version":
                vbanner()
                returnTo()
                continue
            prompt = int(prompted)

        except ValueError:
            input(Text.mainmenu_invalid())
            continue

        if prompt == 1:
            optionOne()
        elif prompt == 2:
            optionTwo()
        elif 2 < prompt < 10:
            input(Text.mainmenu_soon())
        elif prompt == 0:
            goodbyeMessage()
        else:
            input(Text.mainmenu_invalid())

if __name__ == "__main__":
    mainMenu()
