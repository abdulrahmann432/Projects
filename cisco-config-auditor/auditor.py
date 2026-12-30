import re
import sys

BAD = {
    r"^enable password": "Plain enable password: use enable secret",
    r"^username \S+ .*\bpassword\b": "Weak user password: use secret",
    r"^ip http server": "Unencrypted web interface: use no ip http server",
    r"^snmp-server community (public|private)\b": "Default SNMP community: change it",
    r"^snmp-server community \S+ .*\bRW\b": "SNMP can change settings: use RO",
    r"^ +transport input .*\b(telnet|all)\b": "Telnet allowed: use transport input ssh",
    r"^ +no login\b": "Remote login without a password: use login local",
    r"^ +exec-timeout 0 0": "Idle sessions never close: use exec-timeout 5 0",
}

REQUIRED = {
    r"^enable secret": "No enable secret",
    r"^service password-encryption": "Password encryption is off",
    r"^ip ssh version 2": "SSH version 2 not enforced",
    r"^ +access-class": "Remote access not limited by IP",
    r"^logging (host )?\d": "No log server",
    r"^banner": "No login banner",
}


def audit(config):
    def found(pattern):
        return re.search(pattern, config, re.MULTILINE | re.IGNORECASE)

    return [msg for pattern, msg in BAD.items() if found(pattern)] + [
        msg for pattern, msg in REQUIRED.items() if not found(pattern)
    ]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python auditor.py <config file>")
    with open(sys.argv[1]) as file:
        problems = audit(file.read())
    print("\n".join(problems) or "No problems found")
