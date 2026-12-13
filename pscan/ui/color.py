## --- color.py ---

class Theme:
    RESET  = "\x1b[0m"

    @classmethod
    def black(cls, msg):   return f"\x1b[1;38;2;0;0;0m{msg}{cls.RESET}"
    @classmethod
    def success(cls, msg): return f"\x1b[1;38;2;57;255;20m{msg}{cls.RESET}"
    @classmethod
    def error(cls, msg):   return f"\x1b[1;38;2;255;48;48m{msg}{cls.RESET}"
    @classmethod
    def warn(cls, msg):    return f"\x1b[1;38;2;255;255;0m{msg}{cls.RESET}"
    @classmethod
    def dgrey(cls, msg):   return f"\x1b[38;2;169;169;169m{msg}{cls.RESET}"
    @classmethod
    def lgrey(cls, msg):   return f"\x1b[38;2;211;211;211m{msg}{cls.RESET}"
    @classmethod
    def bpurple(cls, msg): return f"\x1b[1;38;2;160;32;240m{msg}{cls.RESET}"
    @classmethod
    def bwhite(cls, msg):  return f"\x1b[1;38;2;255;255;255m{msg}{cls.RESET}"
