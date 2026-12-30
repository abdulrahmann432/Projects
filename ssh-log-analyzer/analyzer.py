import argparse
import re
from collections import defaultdict
from datetime import datetime, timedelta

LOGIN = re.compile(
    r"^(\w{3} +\d+ [\d:]{8}) .*sshd.*: (Failed|Accepted) \S+ for (?:invalid user )?(\S+) from (\S+)"
)


def read_logins(path, year):
    with open(path, errors="replace") as log:
        for line in log:
            if match := LOGIN.match(line):
                time, result, user, ip = match.groups()
                time = datetime.strptime(f"{year} {time}", "%Y %b %d %H:%M:%S")
                yield time, ip, user, result == "Accepted"


def find_attacks(logins, limit=5, minutes=10):
    window = timedelta(minutes=minutes)
    failures = defaultdict(list)
    attacks = {}

    for time, ip, user, success in logins:
        failures[ip] = [t for t in failures[ip] if time - t <= window]
        if not success:
            failures[ip].append(time)
        if len(failures[ip]) >= limit:
            attack = attacks.setdefault(ip, {"peak": 0, "breached": None})
            attack["peak"] = max(attack["peak"], len(failures[ip]))
            if success:
                attack["breached"] = user
    return attacks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Find SSH brute-force attacks in auth.log")
    parser.add_argument("log")
    parser.add_argument("--limit", type=int, default=5, help="failed logins before an alert")
    parser.add_argument("--minutes", type=int, default=10, help="time window")
    parser.add_argument("--year", type=int, default=datetime.now().year)
    args = parser.parse_args()

    attacks = find_attacks(read_logins(args.log, args.year), args.limit, args.minutes)
    for ip, attack in attacks.items():
        print(f"{ip}: {attack['peak']} failed logins in {args.minutes} min")
        if attack["breached"]:
            print(f"  then logged in as {attack['breached']}")
    if not attacks:
        print("No attacks found")
