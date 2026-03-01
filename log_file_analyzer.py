from collections import Counter

log_file = "sample_log.txt"

failed_attempts = []

with open(log_file, "r") as file:
    for line in file:
        if "FAILED LOGIN" in line:
            ip = line.split(" ")[-1].strip()
            failed_attempts.append(ip)

counter = Counter(failed_attempts)

print("Failed Login Attempts by IP:")
for ip, count in counter.items():
    print(f"{ip}: {count} attempts")
