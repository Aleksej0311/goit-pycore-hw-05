# Не впевнений що працює
import sys
import os

def parse_log_line(line: str) -> dict:
    parts = line.strip().split(" ", 3)
    if len(parts) < 4:
        return None
    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2],
        "message": parts[3]
    }

def load_logs(file_path: str) -> list:
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                log_entry = parse_log_line(line)
                if log_entry:
                    logs.append(log_entry)
    except FileNotFoundError:
        print(f"ERROR: file '{file_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"ERROR when reading a file: {e}")
        sys.exit(1)
    return logs

def filter_logs_by_level(logs: list, level: str) -> list:
    return [log for log in logs if log["level"].upper() == level.upper()]

def count_logs_by_level(logs: list) -> dict:
    counts = {}
    for log in logs:
        level = log["level"].upper()
        counts[level] = counts.get(level, 0) + 1
    return counts

def display_log_counts(counts: dict):
    print("Log statistics:")
    print("-" * 30)
    print(f"{'Level':<10} | {'Number':<10}")
    print("-" * 30)
    for level, count in counts.items():
        print(f"{level:<10} | {count:<10}")
    print("-" * 30)

def main():
    if len(sys.argv) < 2:
        print("Using: python main.py <log_file_path> [<level_filter>]")
        sys.exit(1)

    file_path = sys.argv[1]
    level_filter = sys.argv[2] if len(sys.argv) > 2 else None

    if not os.path.exists(file_path):
        print(f"File '{file_path}' not found.")
        sys.exit(1)

    logs = load_logs(file_path)

    if level_filter:
        filtered = filter_logs_by_level(logs, level_filter)
        if not filtered:
            print(f"No level entries '{level_filter.upper()}'.")
        else:
            print(f"Records of the level {level_filter.upper()}:")
            print("-" * 60)
            for log in filtered:
                print(f"{log['date']} {log['time']} {log['level']} {log['message']}")
            print("-" * 60)
    else:
        counts = count_logs_by_level(logs)
        display_log_counts(counts)

if __name__ == "__main__":
    main()