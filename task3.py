import sys
from log_parser import (
    parse_log_line,
    load_logs,
    filter_logs_by_level,
    count_logs_by_level,
    display_log_counts
)

def main():
    if len(sys.argv) < 2:
        print("Вкажіть шлях до лог-файлу. Приклад: python main.py logs.txt")
        return

    file_path = sys.argv[1]
    level = sys.argv[2] if len(sys.argv) > 2 else None

    logs = load_logs(file_path)

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level:
        print(f"\nДеталі логів для рівня '{level.upper()}':")
        filtered = filter_logs_by_level(logs, level)
        for log in filtered:
            print(f"{log['date']} {log['time']} - {log['message']}")

if __name__ == "__main__":
    main()
