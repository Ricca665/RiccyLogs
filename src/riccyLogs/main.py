from colorama import init, Fore, Style
from collections.abc import Callable
import sys

class RiccyLogs():
    def __init__(self) -> None:
        init()

        self.log_types = []
        self.short_name_global = False
        self.enable_colors = True

        # Default log types
        def _ex():
            sys.exit(1)

        self.add_log_type("ERROR",   "ERR",  Fore.RED, _ex)
        self.add_log_type("WARNING", "WARN", Fore.YELLOW)
        self.add_log_type("INFO",    "INFO", Fore.MAGENTA)

    def _print(self, text:str, end="\n"):
        sys.stdout.write(text.join(["", end]))

    def remove_log_type(self, long_name:str) -> None:
        if long_name == "ERROR" or long_name == "WARNING" or long_name == "INFO":
            print("[WARN: RiccyLogs]: Trying to remove built ins!")
            return

        _in = None

        for i in range(len(self.log_types)):
            log_type = self.log_types[i]
            if log_type["long_name"] == long_name:
                _in = i
                break

        if _in != None:
            try:
                self.log_types.pop(_in)
            except IndexError as e:
                # figure out the reason
                if len(self.log_types) <= 0: # list is empty
                    self._print(f"[WARN: RiccyLogs]: Tried to remove log type named {long_name} when log types list was empty!")
                else:
                    self._print(f"[WARN: RiccyLogs]: Unknown error: {e}")
        else:
            if self.is_short_name(long_name):
                self._print(f"[WARN: RiccyLogs]: Unable to find log type named {long_name} (Did you accidentally type the short name?)")
            else:
                self._print(f"[WARN: RiccyLogs]: Unable to find log type named {long_name}")

    def is_short_name(self, long_name:str) -> bool:
        short_names = list([x["short_name"] for x in self.log_types])
        if long_name in short_names:
            return True
        return False
    
    def add_log_type(self, long_name:str, short_name:str|None=None, color:str|None=None, func:Callable|None=None) -> None:
        for i in self.log_types:
            if i["long_name"] == long_name:
                print("[WARN: RiccyLogs]: Log type already exists!")
                return
        
        self.log_types.append({
            "long_name": long_name,
            "short_name": short_name,
            "color": color,
            "func": func
        })

    def log(self, long_name:str, text:str, short_name=False) -> None:
        is_logtype_avaiable = False
        log_dict:dict = {}
        
        for i in self.log_types:
            if i["long_name"] == long_name:
                is_logtype_avaiable = True
                log_dict = i.copy()
                break

        if not is_logtype_avaiable:
            if self.is_short_name(long_name):
                self._print(f"[WARN: RiccyLogs]: {long_name} not found! (Did you use short name instead of long name?)")
            else:
                self._print(f"[WARN: RiccyLogs]: {long_name} not found!")

            self._print(f"[{long_name}] {text}")
            return

        if (log_dict["color"]) != None and self.enable_colors:
            self._print(log_dict["color"], end="")

        if (self.short_name_global or short_name) and log_dict["short_name"] != None:
            self._print(f"[{log_dict["short_name"]}] {text}")
        else:
            self._print(f"[{log_dict["long_name"]}] {text}")     

        if self.enable_colors:
            self._print(Style.RESET_ALL, end="")
    
        if (callable(log_dict["func"])):
            log_dict["func"]()
