def parse_log_line(line: str) -> dict:
    """Парсить один рядок логу у словник"""
    parts = line.split()
    date = parts[0]
    time = parts[1]
    level = parts[2]
    message = " ".join(parts[3:])

    return {
        "date": date,
        "time": time,
        "level": level,
        "message": message
    }


def load_logs(file_path: str) -> list:
    """Завантажує лог-файл і повертає список словників"""
    logs = []
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():  # пропускаємо порожні рядки
                parsed = parse_log_line(line.strip())
                logs.append(parsed)
    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    """Повертає всі логи вказаного рівня"""
    return [log for log in logs if log["level"].upper() == level.upper()]


def count_logs_by_level(logs: list) -> dict:
    """Підраховує кількість логів кожного рівня"""
    counts = {}
    for log in logs:
        level = log["level"]
        counts[level] = counts.get(level, 0) + 1
    return counts


def display_log_counts(counts: dict):
    """Виводить таблицю зі статистикою логів"""
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for level, count in counts.items():
        print(f"{level:<16} | {count}")
