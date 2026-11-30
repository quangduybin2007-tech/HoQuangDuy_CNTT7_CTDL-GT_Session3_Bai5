from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    try:
        k = int(input("Số lượt cần xem: "))
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return
    for i, (card, minute) in enumerate(latest(logs, k), 1):
        print(f"{i}. {to_text(minute)} | {card}")


def add_menu(logs):
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")
    try:
        card, minute = add_swipe(logs, card, time_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi lượt {card} lúc {to_text(minute)}. Tổng {len(logs)} lượt.")


def search_menu(logs):
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ").strip()
    if choice == "1":
        card = input("Mã thẻ: ").strip().upper()
        if len(card) != 6 or not card.startswith("VT") or not all("0" <= c <= "9" for c in card[2:]):
            print("Lỗi: Mã thẻ phải gồm VT và 4 chữ số")
            return
        print(f"Thẻ {card} quẹt {count_card(logs, card)} lượt.")
    elif choice == "2":
        hour, total = busiest_hour(logs)
        if hour is None:
            print("Chưa có lượt quẹt.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {total} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    previous_count = previous_busiest = None
    for n, count_ms, busiest_ms in benchmark(SIZES):
        count_text = f"{count_ms:.2f}"
        busiest_text = f"{busiest_ms:.2f}"
        if previous_count is not None:
            count_text += f" (x{count_ms / previous_count:.1f})"
            busiest_text += f" (x{busiest_ms / previous_busiest:.1f})"
        print(f"{n} | {count_text} | {busiest_text}")
        previous_count, previous_busiest = count_ms, busiest_ms


def main():
    logs = make_logs()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                latest_menu(logs)
            elif choice == "2":
                add_menu(logs)
            elif choice == "3":
                search_menu(logs)
            elif choice == "4":
                benchmark_menu()
            elif choice == "5":
                print("Đã lưu nhật ký. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except EOFError:
            break


if __name__ == "__main__":
    main()
