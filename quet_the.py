import re
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    text = text.strip()
    if re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", text) is None:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    hour, minute = map(int, text.split(":"))
    return hour * 60 + minute


def latest(logs, k):
    if type(k) is not int or k <= 0:
        raise ValueError("Số lượt phải là số nguyên dương")
    return [logs[i] for i in range(len(logs) - 1, max(-1, len(logs) - k - 1), -1)]


def add_swipe(logs, card, time_text):
    card = card.strip().upper()
    if re.fullmatch(r"VT[0-9]{4}", card) is None:
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    minute = parse_time(time_text)
    if logs and minute < logs[-1][1]:
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})")
    swipe = [card, minute]
    logs.append(swipe)
    return swipe


def count_card(logs, card):
    card = card.strip().upper()
    return sum(1 for logged_card, _ in logs if logged_card.upper() == card)


def busiest_hour(logs):
    if not logs:
        return None, 0
    counts = [0] * 24
    for _, minute in logs:
        counts[minute // 60] += 1
    hour = max(range(24), key=counts.__getitem__)
    return hour, counts[hour]


def benchmark(sizes, number=10):
    rows = []
    for n in sizes:
        logs = make_big_logs(n)
        count_ms = timeit.timeit(lambda: count_card(logs, "VT1000"), number=number) * 1000 / number
        busiest_ms = timeit.timeit(lambda: busiest_hour(logs), number=number) * 1000 / number
        rows.append((n, count_ms, busiest_ms))
    return rows
