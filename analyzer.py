import re

LOG_FILE = "sample_auth.log"

# Regex to match failed SSH logins
# (?:invalid user )? means "optionally match 'invalid user '"
FAILED_PATTERN = re.compile(
    r"Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+) port (\d+)"
)

def parse_failed_logins(path):
    results = []
    with open(path, "r") as f:
        for line in f:
            match = FAILED_PATTERN.search(line)
            if match:
                username, ip, port = match.groups()
                results.append({"user": username, "ip": ip, "port": port})
    return results

if __name__ == "__main__":
    failures = parse_failed_logins(LOG_FILE)
    print(f"Total failed logins found: {len(failures)}\n")
    for entry in failures:
        print(entry)