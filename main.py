import logging

# =========================
# LOGGING CONFIG
# =========================
logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

# =========================
# DATA
# =========================
roster_list = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


# =========================
# HELPER FUNCTION
# =========================
def calculate_actual_pay(player):
    """
    Tính lương thực nhận
    Active = 100%
    Benched = 50%
    """
    if player.get("status") == "Benched":
        return player["salary"] * 0.5
    return player["salary"]


# =========================
# 1. DISPLAY ROSTER
# =========================
def display_roster(roster_list):
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print("ID | Name | Role | Salary | Status")
    print("-" * 50)

    for player in roster_list:
        try:
            status = player.get("status", "Unknown")
            name = player["name"]

            if status == "Benched":
                name += " [DỰ BỊ]"

            print(
                f"{player['player_id']} | "
                f"{name} | "
                f"{player['role']} | "
                f"{player['salary']} | "
                f"{status}"
            )

        except KeyError:
            print("Lỗi: thiếu dữ liệu player")
            logging.error("Missing player key in roster display")

    logging.info("Coach viewed the team roster.")


# =========================
# 2. SIGN PLAYER
# =========================
def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ ---")

    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    # check duplicate
    for p in roster_list:
        if p["player_id"] == player_id:
            print("Mã đã tồn tại.")
            logging.warning(f"Duplicate player ID {player_id}")
            return

    name = input("Nhập tên: ").strip()
    role = input("Nhập vị trí: ").strip()

    # salary validation
    while True:
        try:
            salary = float(input("Nhập lương: "))
            if salary <= 0:
                raise ValueError("Salary must be positive")
            break
        except ValueError:
            print("Lương không hợp lệ. Nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }

    roster_list.append(new_player)

    print(f"Đã chiêu mộ {name}")
    logging.info(f"Signed new player {name} with salary {salary}")


# =========================
# 3. UPDATE PLAYER
# =========================
def update_player_status(roster_list):
    print("\n--- CẬP NHẬT TUYỂN THỦ ---")

    player_id = input("Nhập ID: ").strip().upper()

    player = None
    for p in roster_list:
        if p["player_id"] == player_id:
            player = p
            break

    if not player:
        print("Không tìm thấy tuyển thủ.")
        logging.warning(f"Player ID {player_id} not found")
        return

    print(f"Tên: {player['name']}")
    print(f"Lương: {player['salary']}")
    print(f"Trạng thái: {player['status']}")

    print("\n1. Cập nhật lương")
    print("2. Cập nhật trạng thái")

    choice = input("Chọn: ")

    if choice == "1":
        while True:
            try:
                new_salary = float(input("Nhập lương mới: "))
                if new_salary <= 0:
                    raise ValueError()
                break
            except ValueError:
                print("Lương không hợp lệ.")
                logging.error("Invalid salary update input")

        old_salary = player["salary"]
        player["salary"] = new_salary

        logging.info(
            f"Updated player {player_id} salary from {old_salary} to {new_salary}"
        )

    elif choice == "2":
        new_status = input("Active / Benched: ").title()
        player["status"] = new_status

        logging.info(
            f"Updated player {player_id} status to {new_status}"
        )

    print("Cập nhật thành công.")


# =========================
# 4. PAYROLL REPORT
# =========================
def generate_payroll_report(roster_list):
    print("\n--- QUỸ LƯƠNG ---")

    if not roster_list:
        print("Đội hình trống.")
        return

    total = 0

    for p in roster_list:
        try:
            pay = calculate_actual_pay(p)
            total += pay

            print(
                f"{p['player_id']} | {p['name']} | "
                f"{p['status']} | {p['salary']} | {pay}"
            )

        except KeyError:
            logging.error("Missing key while generating payroll report")
            print("Lỗi dữ liệu player.")

    print("-" * 40)
    print("Tổng quỹ lương:", total)

    logging.info(f"Generated monthly payroll report. Total: {total}")


# =========================
# MENU
# =========================
def main():
    while True:
        print("\n===== RIKKEI ESPORTS =====")
        print("1. Xem đội hình")
        print("2. Chiêu mộ")
        print("3. Cập nhật")
        print("4. Báo cáo lương")
        print("5. Thoát")

        choice = input("Chọn: ")

        match choice:
            case "1":
                display_roster(roster_list)
            case "2":
                sign_player(roster_list)
            case "3":
                update_player_status(roster_list)
            case "4":
                generate_payroll_report(roster_list)
            case "5":
                logging.info("System shutdown")
                break
            case _:
                print("Lựa chọn không hợp lệ")
                logging.warning("Invalid menu choice")


if __name__ == "__main__":
    main()