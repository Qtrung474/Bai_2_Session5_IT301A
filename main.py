"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()
    if not text.isdigit():
        raise ValueError(message)
    value = int(text)
    if value < low or value > high:
        raise ValueError(message)
    return value


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            money_text = input("Tiền gửi (đồng): ")
            rate_text = input("Lãi suất (%/năm): ")
            try:
                new_principal = parse_money(money_text)
                new_rate_bp = parse_rate(rate_text)
                principal = new_principal
                rate_bp = new_rate_bp
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            if principal is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue
            try:
                months = read_count("Số tháng: ", 1, 600, "Số tháng phải là số nguyên từ 1 đến 600")
                balance = balance_after(principal, rate_bp, months)
                print(f"Sau {months} tháng: {money(balance)}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            if principal is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue
            target_text = input("Số tiền mục tiêu (đồng): ")
            try:
                target = parse_money(target_text)
                needed_months = months_to_reach(principal, rate_bp, target)
                print(f"Cần {needed_months} tháng để đạt {money(target)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            if principal is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue
            try:
                years = read_count("Số năm: ", 1, 50, "Số năm phải là số nguyên từ 1 đến 50")
                balances = yearly_table(principal, rate_bp, years)
                year_index = 1
                for balance in balances:
                    print(f"Năm {year_index}: {money(balance)}")
                    year_index += 1
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
