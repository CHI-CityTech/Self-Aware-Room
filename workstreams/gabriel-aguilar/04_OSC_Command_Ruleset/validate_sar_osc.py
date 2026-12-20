"""Check OSC addresses against the SAR OSC Command Ruleset v1.0.

Usage: python validate_sar_osc.py /sar/video/td/clipswitch/select/0 [more addresses]
Exit code 0 if every address is valid, 1 otherwise.
"""
import re
import sys

SYSTEMS = ("video", "audio", "light", "sensor", "semantic", "show", "sys")
ACTIONS = ("set", "select", "go", "stop", "pause", "toggle", "get", "report",
           "ack", "heartbeat", "fault", "reset")
PATTERN = re.compile(
    r"^/sar/(" + "|".join(SYSTEMS) + r")/[a-z][a-z0-9_]*/[a-z][a-z0-9_]*/("
    + "|".join(ACTIONS) + r")/([0-9]+|all)$"
)
ALL_ACTIONS = ("stop", "reset", "toggle")


def check(address):
    """Return None if the address follows the ruleset, otherwise a reason."""
    if not PATTERN.match(address):
        parts = address.strip("/").split("/")
        if len(parts) != 6 or parts[0] != "sar":
            return "must be /sar/<system>/<software>/<process>/<action>/<index>"
        return "a flag, action or index is not in the ruleset (lowercase, closed lists)"
    action, index = address.split("/")[-2:]
    if index == "all" and action not in ALL_ACTIONS:
        return "'all' is only allowed with stop, reset and toggle"
    return None


if __name__ == "__main__":
    ok = True
    for a in sys.argv[1:]:
        why = check(a)
        print(("OK    " if why is None else "FAIL  ") + a + ("" if why is None else "  (" + why + ")"))
        ok = ok and why is None
    sys.exit(0 if ok else 1)
