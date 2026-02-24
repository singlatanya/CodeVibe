from datetime import datetime

def log_event(message):
    log_file = "data/logs/enforcement_log.txt"
    with open(log_file, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")