import _io, io, sys, os
from src.riccyLogs import RiccyLogs


def test_all():
    def init_test():
        _init = RiccyLogs()
        assert isinstance(_init, RiccyLogs), "Failed to initialize RiccyLogs!"

    def basic_logging():
        _logs = RiccyLogs()

        # tell it to NOT print colors so then i won't have to clear out the ANSI escape codes
        _logs.enable_colors = False

        # some shit to get output
        print("INITIALIZING STDOUT!")
        buffer = io.BytesIO()
        textiowrapper = _io.TextIOWrapper(buffer)        
        og = sys.stdout
        sys.stdout = textiowrapper
        _logs.log("WARNING", "hi")
        sys.stdout.flush()

        sys.stdout = og

        textiowrapper.seek(0)

        output = textiowrapper.read().strip()
        textiowrapper.close()
        assert output == "[WARNING] hi", f"Text isn't printed correctly!"

    def add_remove_logging():
        # Dear developer, that isn't riccy
        # I'm sorry for the crimes i commited

        _logs = RiccyLogs()
        _logs.enable_colors = False

        # clear log types, as it doesn't matter now
        _logs.log_types = []

        # firstly basic add
        _logs.add_log_type("TESTING", "TEST")

        # checks if it's normal looking
        assert _logs.log_types == [{
            "long_name": "TESTING",
            "short_name": "TEST",
            "color": None,
            "func": None
        }], "Log type added incorrectly"

        # then remove it and check
        _logs.remove_log_type("TESTING")
        assert _logs.log_types == [], "Singular log type removed incorrectly"

        # now since the array is empty again, readd things
        _logs.add_log_type("TESTING1", "TEST1")
        _logs.add_log_type("TESTING2", "TEST2")

        # backup TESTING1's dictionary
        _log_remaining = _logs.log_types[0]
        _logs.remove_log_type("TESTING2")

        # checks if it's the oly one
        assert _logs.log_types == [_log_remaining], "Multiple log type removed incorrectly (number 1)"

        # readd testing 2
        _logs.add_log_type("TESTING2", "TEST2")

        # gets TESTING2's dictionary
        _log_remaining = _logs.log_types[1]
        _logs.remove_log_type("TESTING1")

        # checks again
        assert _logs.log_types == [_log_remaining], "Multiple log type removed incorrectly (number 2)"

    def failsaves_check():
        _logs = RiccyLogs()
        _logs.enable_colors = False
    
        # some shit to get output
        print("INITIALIZING STDOUT!")
        buffer = io.BytesIO()
        textiowrapper = _io.TextIOWrapper(buffer)        
        og = sys.stdout
        sys.stdout = textiowrapper
        _logs.remove_log_type("WARNING")
        sys.stdout.flush()

        sys.stdout = og

        textiowrapper.seek(0)

        output = textiowrapper.read().strip()
        textiowrapper.close()
        assert output == "[WARN: RiccyLogs]: Trying to remove built ins!", f"No failsafe for removing built ins!"

        # some shit to get output, again
        buffer = io.BytesIO()
        textiowrapper = _io.TextIOWrapper(buffer)        
        og = sys.stdout
        sys.stdout = textiowrapper
        _logs.remove_log_type("invalid")
        sys.stdout.flush()
        sys.stdout = og

        textiowrapper.seek(0)

        output = textiowrapper.read().strip()
        textiowrapper.close()
        assert output == "[WARN: RiccyLogs]: Unable to find log type named invalid", f"No failsafe for removing invalid log types!"

    init_test()
    basic_logging()
    add_remove_logging()
    failsaves_check()
