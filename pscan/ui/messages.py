## --- messages.py ---

from ui.color import Theme

class Text:
    MAINMENUPROMPT        = "root@pscan# "
    MAINMENURETURN        = Theme.bpurple("\n[") + Theme.bwhite(">") + Theme.bpurple("] ") + Theme.bwhite("Enter to return to menu. ")
    MAINMENUSOON          = Theme.bwhite("[") + Theme.warn("*") + Theme.bwhite("] ") + Theme.bwhite("Coming Soon - Enter to continue")
    MAINMENUINVALID       = "\nInvalid Input - Press Enter To Retry "
    MESSAGESGOODBYE       = Theme.bwhite("\n[") + Theme.success("*") + Theme.bwhite("] Thanks for using PScan. Goodbye")
    MESSAGESENTERIP       = Theme.bpurple("\n[") + Theme.bwhite(">") + Theme.bpurple("] ") + Theme.bwhite("Target host ip: ")    
    MESSAGESCONTINUE      = Theme.bpurple("\n[") + Theme.bwhite(">") + Theme.bpurple("] ") + Theme.bwhite("Continue? (y/n): ")
    MESSAGESINVALID       = Theme.error("[") + Theme.bwhite("*") + Theme.error("] ") + Theme.error("Invalid input - Please enter y or n")
    PINGPONGWARN          = Theme.warn("\n[") + Theme.bwhite("*") + Theme.warn(f"] ")
    PINGPONGHOST          = Theme.warn("[") + Theme.bwhite("*") + Theme.warn("] ") + Theme.bwhite("Host: ")
    PINGPONGVALID         = Theme.bwhite(" is a valid address.")
    PINGPONGERROR         = Theme.error("[") + Theme.bwhite("*") + Theme.error("] ")
    PINGPONGNOREPLY       = Theme.bwhite(" didn't respond to ping. (Might just block ICMP or incorrect address/network error)")
    PINGPONGRSCAN         = Theme.bpurple("[") + Theme.bwhite(">") + Theme.bpurple("] ") + Theme.bwhite("Scan anyway? (y/n) ")
    PINGPONGABORTING      = Theme.error("\n[") + Theme.bwhite("*") + Theme.error("] ") + Theme.bwhite("Aborting scan for ") 
    PINGPONGENTERYN       = Theme.error("[") + Theme.bwhite("*") + Theme.error("] Invalid input - Please enter y or n.")
    PINGPONGSETFIRST      = Theme.warn("[") + Theme.bwhite("*") + Theme.warn("] ") + Theme.bwhite("Pscan uses a port range (low port -> high port) or Press Enter for defaults") + Theme.warn("\n[") + Theme.bwhite("*") + Theme.warn("] ") + Theme.bwhite("Enter number for starting port or enter for default scan: ")
    PINGPONGSETLOW        = Theme.bwhite("[") + Theme.success("*") + Theme.bwhite("] ") + Theme.bwhite("Set low port to 1 (default)")
    PINGPONGSETLAST       = Theme.warn("[") + Theme.bwhite("*") + Theme.warn("] ") + Theme.bwhite("Enter number for last port to scan: ")
    PINGPONGSETHIGH       = Theme.bwhite("[") + Theme.success("*") + Theme.bwhite("] ") + Theme.bwhite("Set high port to 1000 (default)")
    PINGPONGNOTVALID      = Theme.error("[") + Theme.bwhite("*") + Theme.error("] Not a valid number input — defaulting to 1-1000.")
    TCPHOST               = Theme.bwhite("[") + Theme.error("*") + Theme.bwhite("] Host: ")
    TCPBADDNS             = Theme.bwhite(" is not a valid domain name.")
    TCPPORT               = Theme.bwhite("[") + Theme.success("*") + Theme.bwhite(f"] Port ")
    TCPOPENPORT           = Theme.bwhite(" is ") + Theme.success("OPEN")
    TCPOPENREPORT         = Theme.bwhite("[") + Theme.success("*") + Theme.bwhite("] ") + Theme.success("Open: ")  
    TCPCLOSEDREPORT       = Theme.error(" Closed: ")
    TCPTOTALREPORT        = Theme.warn(" Total: ")
    TCPCOMPLETE           = Theme.bwhite("[") + Theme.success("*") + Theme.bwhite("] ") + Theme.success("TCP Scan Complete")
    UDPSUCCESSPORT        = Theme.bwhite("[") + Theme.success("*") + Theme.bwhite("] Port ")
    UDPOPENPORT           = Theme.bwhite(" is ") + Theme.success("OPEN")
    UDPERRORPORT          = Theme.bwhite("[") + Theme.error("*") + Theme.bwhite("] Port ")
    UDPCLOSEDPORT         = Theme.bwhite(" is ") + Theme.error("CLOSED")
    UDPWARNPORT           = Theme.bwhite("[") + Theme.warn("*") + Theme.bwhite("] Port ")
    UDPFILTEREDPORT       = Theme.bwhite(" is ") + Theme.warn("OPEN | FILTERED")
    UDPERRORHOST          = Theme.bwhite("[") + Theme.error("*") + Theme.bwhite("] Host: ")
    UDPBADDNS             = Theme.bwhite(" is not a valid domain name.")
    UDPREPROBE            = Theme.warn("[") + Theme.bwhite("*") + Theme.warn("] ") + Theme.bwhite("RE-PROBE ")
    UDPREPROBEPROMPT      = Theme.bwhite(" FILTERED PORTS? (y/n): ")
    UDPABORTPROBE         = Theme.error("[") + Theme.bwhite("*") + Theme.error("] ") + Theme.bwhite("RE-PROBE Aborted")
    UDPINVALIDINPUT       = Theme.error("[") + Theme.bwhite("*") + Theme.error("] ") + Theme.bwhite("Invalid Input - RE-PROBE Failed")
    UDPHOST               = Theme.bwhite("\nHost: ")
    UDPSUCCESS            = Theme.bwhite("[") + Theme.success("*") + Theme.bwhite("] ") 
    UDPOPEN               = Theme.bwhite(" ports ") + Theme.success("OPEN")
    UDPCLOSED             = Theme.bwhite(" ports ") + Theme.error("CLOSED")
    UDPFILTERED           = Theme.bwhite(" ports ") + Theme.warn("OPEN | FILTERED")
    UDPTOTAL              = Theme.bwhite(" ports TOTAL")
    UDPCOMPLETE           = Theme.bwhite("[") + Theme.success("*") + Theme.bwhite("] ") + Theme.success("UDP Scan Complete")

    @classmethod
    def mainmenu_prompt(cls):           return Theme.error(cls.MAINMENUPROMPT)
    @classmethod
    def mainmenu_return_to_menu(cls):   return (cls.MAINMENURETURN)
    @classmethod
    def mainmenu_soon(cls):             return (cls.MAINMENUSOON)
    @classmethod
    def mainmenu_invalid(cls):          return (cls.MAINMENUINVALID)
    @classmethod
    def messages_goodbye(cls):          return (cls.MESSAGESGOODBYE)
    @classmethod
    def messages_enter_ip(cls):         return (cls.MESSAGESENTERIP)
    @classmethod
    def messages_continue(cls):         return (cls.MESSAGESCONTINUE)
    @classmethod
    def messages_invalid(cls):          return (cls.MESSAGESINVALID)
    @classmethod
    def pingpong_warn(cls):             return (cls.PINGPONGWARN)
    @classmethod
    def pingpong_host(cls):             return (cls.PINGPONGHOST)
    @classmethod
    def pingpong_valid(cls):            return (cls.PINGPONGVALID)
    @classmethod
    def pingpong_error(cls):            return (cls.PINGPONGERROR)
    @classmethod
    def pingpong_noreply(cls):          return (cls.PINGPONGNOREPLY)
    @classmethod
    def pingpong_rscan(cls):            return (cls.PINGPONGRSCAN)
    @classmethod
    def pingpong_aborting(cls):         return (cls.PINGPONGABORTING)
    @classmethod
    def pingpong_enter_yn(cls):         return (cls.PINGPONGENTERYN)
    @classmethod
    def pingpong_set_first(cls):        return (cls.PINGPONGSETFIRST)
    @classmethod
    def pingpong_set_low(cls):          return (cls.PINGPONGSETLOW)
    @classmethod
    def pingpong_set_last(cls):         return (cls.PINGPONGSETLAST)
    @classmethod
    def pingpong_set_high(cls):         return (cls.PINGPONGSETHIGH)
    @classmethod
    def pingpong_not_valid(cls):        return (cls.PINGPONGNOTVALID)
    @classmethod
    def tcp_host(cls):                  return (cls.TCPHOST)
    @classmethod
    def tcp_bad_dns(cls):               return (cls.TCPBADDNS)
    @classmethod
    def tcp_port(cls):                  return (cls.TCPPORT)
    @classmethod
    def tcp_open_port(cls):             return (cls.TCPOPENPORT)
    @classmethod
    def tcp_open_report(cls):           return (cls.TCPOPENREPORT)
    @classmethod
    def tcp_closed_report(cls):         return (cls.TCPCLOSEDREPORT)
    @classmethod
    def tcp_total_report(cls):          return (cls.TCPTOTALREPORT)
    @classmethod
    def tcp_complete(cls):              return (cls.TCPCOMPLETE)
    @classmethod
    def udp_success_port(cls):          return (cls.UDPSUCCESSPORT)
    @classmethod
    def udp_open_port(cls):             return (cls.UDPOPENPORT)
    @classmethod
    def udp_error_port(cls):            return (cls.UDPERRORPORT)
    @classmethod
    def udp_closed_port(cls):           return (cls.UDPCLOSEDPORT)
    @classmethod
    def udp_warn_port(cls):             return (cls.UDPWARNPORT)
    @classmethod
    def udp_filtered_port(cls):         return (cls.UDPFILTEREDPORT)
    @classmethod
    def udp_error_host(cls):            return (cls.UDPERRORHOST)
    @classmethod
    def udp_bad_dns(cls):               return (cls.UDPBADDNS)
    @classmethod
    def udp_reprobe(cls):               return (cls.UDPREPROBE)
    @classmethod
    def udp_reprobe_prompt(cls):        return (cls.UDPREPROBEPROMPT)
    @classmethod
    def udp_abort_probe(cls):           return (cls.UDPABORTPROBE)
    @classmethod
    def udp_invalid_input(cls):         return (cls.UDPINVALIDINPUT)
    @classmethod
    def udp_host(cls):                  return (cls.UDPHOST)
    @classmethod
    def udp_success(cls):               return (cls.UDPSUCCESS)
    @classmethod
    def udp_open(cls):                  return (cls.UDPOPEN)
    @classmethod
    def udp_closed(cls):                return (cls.UDPCLOSED)
    @classmethod
    def udp_filtered(cls):              return (cls.UDPFILTERED)
    @classmethod
    def udp_total(cls):                 return (cls.UDPTOTAL)
    @classmethod
    def udp_complete(cls):              return (cls.UDPCOMPLETE)
