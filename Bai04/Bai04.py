""" 
Quy tắc đặt tên (Naming Conventions): 
Tên biến và hàm phải dùng chuẩn snake_case (viết thường, phân tách bằng dấu gạch dưới). 
Tên Class phải dùng PascalCase (viết hoa chữ cái đầu mỗi từ) và Hằng số (Constants) phải viết hoa hoàn toàn UPPER_SNAKE_CASE.

Hàm chỉ làm 1 việc (Single Responsibility - SRP): Mỗi hàm chỉ đảm nhận duy nhất một nhiệm vụ cụ thể. 
=> Điều này giúp hàm ngắn gọn, dễ tái sử dụng và kiểm thử (test) hơn.

Sử dụng Docstrings: Viết tài liệu mô tả bằng cặp dấu nháy kép ''' ''' 
cho Class, Module và Function để giải thích 'làm gì' (What) 
thay vì dùng comment giải thích code "như thế nào" (How)

cấu hình file log là roster.log và lưu theo [Thời gian] - [Level] - [Message]).

Input: 
    Nhập mã cần được cập nhật
Output:
    => Thông báo mã tuyển thủ nào đó được cập nhật thành công !
    + Nếu khoogn tìm được thì hết => Thông báo không tìm thấy
    + Còn có => 
    + Nhập Chức năng muốn được cập nhâtj
    nếu 1 thì nhập mức lương
    => Nhập thì thống báo thành công 
    + Nếu 2 thì chọn trạng thái cần đượcc cập nhâtj
    => Nếu 1 trong 2 thì thông báo thành công ! Hết
    Lỗi: Tìm không thấy mã ID, 
    Nhập chức năng ngoài 1 và 2
    + chức năng 1 nhập lương thì sai
    + Chức năng 2 Chọn trạng thái thì chọn ngoài 2 trạng thái đó !
"""
import logging

LINE = "="*60
LINETHIN = "-"*60

roster = [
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
        "status": "Benched" # Tuyển thủ dự bị
    }
]

formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

logger = logging.getLogger("He_Thong_Quy_Luong")
logger.setLevel(logging.DEBUG)

file_handler = logging.FileHandler("roster_app.log", encoding="utf-8")
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

logger.addHandler(file_handler)

def check_the_list_is_empty(roster_list) -> bool:
    if(len(roster_list) == 0):
        return True
    return False 
def check_id_is_in_the_list(match_list, id_to_find) -> bool:
    return any(item["player_id"] == id_to_find for item in match_list)
def find_match_by_id(match_list, id_to_find) -> int:
    return next((i for i, value in enumerate(match_list) if (value["player_id"] == id_to_find)), -1)
def check_number(num) -> int | None:
    try:
        num = int(num)
        if(num < 0):
            print("Điểm số phải lớn hơn hoặc bằng 0")
            logger.error("Negative score input detected: -1")
            return None 
    except Exception:
        print("Điểm số phải là số nguyên vui lòng nhập lại")
        logger.error(f"Invalid score input. Error: invalid literal for int() with base 10: '{num}'")
        return None
    else:
        return num

def check_float(float_input) -> float | None:
    try:
        float_input = int(float_input)
        if(float_input < 0):
            print("Lương phải là số dương. Vui lòng nhập lại.")
            logger.error("Negative salary input detected: -1")
            return None 
    except Exception:
        print("Lương phải là số nguyên vui lòng nhập lại")
        logger.error(f"Failed to sign player - Invalid salary input")
        return None
    else:
        return float_input
    
def display_roster(roster_list):
    """ 
        HÀM NÀY ĐỂ HIỆN DANH SÁCH THÀNH VIÊN !
    """
    if(check_the_list_is_empty(roster_list)):
        logger.warning("Đội hình hiện đang trống.")
        return 
    print("ĐỘI HÌNH RIKKEI ESPORT".center(96, "="))
    print(f'| {"ID":<10} | {"TÊN TUYỂN THỦ":<25} | {"VỊ TRÍ":<15} | {"LƯƠNG":<15} | {"TRẠNG THÁI":<15} |')
    print("-"*96)
    for player in roster_list:
        if(player["status"] == "Benched"):
            name_player = str(player.get("name")) + " [DỰ BỊ]" 
        else:
            name_player = str(player.get("name"))
        name_player = str(name_player)
        print(f'| {player.get("player_id", "???"):<10} | '
              f'{name_player:<25} | '
              f'{player.get("role", "???"):<15} | '
              f'{player.get("salary", "???"):<15} | '
              f'{player.get("status", "???"):<15} |')
    print("="*96)
    logger.info("Coach viewed the team roster")

def sign_player(roster_list) -> None:
    """ 
        HÀM NÀY ĐỂ CHIÊU MỘ TUYỂN THỦ VÀO LIST
    """
    print("-"*90)
    print(" THÊM TUYỂN THỦ MỚI ".center(90, "="))
    while True:
        id_player_to_add = input("Nhập mã tuyển thủ: ").strip().upper()
        if (not id_player_to_add):
            print("Mã tuyển thủ không được để trống !")
            logger.warning("User tried to add a player with empty match ID")
            continue 
        if(check_id_is_in_the_list(roster_list, id_player_to_add)):
            print(f"Lỗi: Mã tuyển thủ đấy {id_player_to_add} đã tồn tại")
            logger.warning(f"Failed to sign player - Duplicate player ID {id_player_to_add}")
            continue 
        break 
    while True:
        new_player_name = input("Nhập tên tuyển thủ: ").strip().title()
        if(not new_player_name):
            print("Tên tuyển thủ không được để trống ! Vui lòng nhập lại")
            logger.warning("User tried to add a player with empty name")
            continue 
        break 
    while True:
        player_role = input("Nhập vị trí thi đấu: ").strip().title()
        if(not player_role):
            print("Vị trí không được để trống ! Vui lòng nhập lại")
            logger.warning("User tried to add a match with empty role")
            continue 
        break
    while True:
        player_salary = check_float(input("Nhập mức lương hàng tháng: "))
        if(player_salary is None):
            continue 
        break 
    roster_list.append(
        {
            "player_id": id_player_to_add,
            "name": new_player_name,
            "role": player_role,
            "salary": player_salary,
            "status": "Active",
        }
    )
    print(f"Đã chiêu mộ tuyển thủ {new_player_name} thành công")
    logger.info(f"Signed new player {new_player_name} with salary {player_salary}")
    

def  update_player_status(roster_list):
    """ 
        HÀM NÀY ĐỂ CẬP NHẬT 
    """    
    print("-"*90)
    print(" CẬP NHẬT TỶ SỐ TRẬN ĐẤU ".center(90, "="))
    while True:
        id_match_to_update = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
        if (not id_match_to_update):
            print("Mã tuyển thủ không được để trống !")
            logger.warning("User tried to add a match with empty player ID")
            continue 
        if(not check_id_is_in_the_list(roster_list, id_match_to_update)):
            print(f"Lỗi: Không tìm thấy tuyển thủ mang mã {id_match_to_update}.")
            logger.warning(f"Failed to update player - Player ID {id_match_to_update} not found")
            continue 
        break 
    find_index = find_match_by_id(roster_list,  id_match_to_update)
    print(
        f"Tuyển thủ: {roster[find_index]["name"]} \n"
        f"Vị trí: {roster[find_index]["role"]} \n"
        f"Lương hiện tại: {roster[find_index]["salary"]:,} \n"
        f"Trạng thái: {roster[find_index]["status"]} \n"
        )
    choose = input(
        f"Bạn muốn cập nhật \n"
        f"1. Cập nhật lương \n"
        f"2. Cập nhật trạng thái thi đấu \n"
        f"Chọn chức năng cập nhật: "
    ).strip()
    
    if not choose:
        print("Chức năng không để trống !")
        return 
    match choose:
        case "1":
            print()
            old_salary = roster_list[find_index]["salary"]
            while True:
                new_salary = check_float(input("Nhập lương mới: "))
                if (new_salary is None):
                    continue 
                break
            roster_list[find_index].update(
                {
                    "salary": new_salary,
                }
            )
            logger.info(f"Updated player P01 salary from {old_salary} to {new_salary}")
            print(f"Thành công: Đã cập nhật lương cho tuyển thủ {id_match_to_update}")
            print()
        case "2":
            print()
            old_status = roster[find_index]["status"]
            new_status = input(
                f"Chọn trạng thái mới: \n"
                f"1. Active \n"
                f"2. Benched \n"
                f">> Nhập lựa chọn trạng thái"
                )
            match new_status:
                case "1":
                    
                    print()
                    roster_list[find_index].update(
                        {
                            "status": "Active",
                        }
                    )
                    logger.info(f"Updated player P01 salary from {old_status} to {"Active"}")
                    print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {id_match_to_update}")
                    print()
                    print()
                case "2":
                    print()
                    roster_list[find_index].update(
                        {
                            "status": "Benched",
                        }
                    )
                    logger.info(f"Updated player P01 salary from {old_status} to {"Benched"}")
                    print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {id_match_to_update}")
                    print()
                case _:
                    print("Chức năng không phù hợp !")
            print()
        case _:
            print("Lựa chọn không phù hợp !")
        
def calculate_actual_pay(player_dict):
    if player_dict["status"] == "Benched":
        return player_dict["salary"] * 0.5
    return player_dict["salary"]
def generate_payroll_report(roster_list):
    """ 
        HÀM THỐNG KÊ :Đ
    """
    if(check_the_list_is_empty(roster_list)):
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        logger.info(f"Generated monthly payroll report. Total: {0.0}.")
        return 
    print("-"*96)
    print(" BÁO CÁO LƯƠNG HÀNG THÁNG ".center(96, "="))
    print(f'| {"ID":<10} | {"TÊN TUYỂN THỦ":<25} | {"TRẠNG THÁI":<15} | {"LƯƠNG":<15} | {"LƯƠNG THỰC HIỆN":<15} |')
    print("-"*96)
    total_payroll = 0.0

    for player in roster_list:
        try:
            salary = player["salary"]
            status = player["status"]
            actual_salary = calculate_actual_pay(player)

            total_payroll += actual_salary

            print(
                f'| {player["player_id"]:<10} | '
                f'{player["name"]:<25} | '
                f'{status:<15} | '
                f'{salary:<15,.1f} | '
                f'{actual_salary:<15,.1f} |'
            )

        except KeyError as e:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logger.error(
                f"Missing key while generating payroll report: {e}"
            )

    print("-" * 96)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")

    logger.info(f"Generated monthly payroll report. Total: {total_payroll:,}.")
    
def show_menu() -> int:
    """  
        HÀM NÀY CHỈ HIỆN MENU ;-; 
    """
    return int(input(
        f'{LINETHIN}\n'
        f'{" HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS ".center(60, "=")}\n'
        f'{"[1]. Xem đội hình thi đấu hiện tại".ljust(60, " ")}\n'
        f'{"[2]. Chiêu mộ tuyển thủ mới".ljust(60, " ")}\n'
        f'{"[3]. Cập nhật lương & trạng thái thi đấu".ljust(60, " ")}\n'
        f'{"[4]. Báo cáo quỹ lương hàng tháng".ljust(60, " ")}\n'
        f'{"[5]. Thoát hệ thống".ljust(60, " ")}\n'
        f'{LINE}\n'
        f'>>> Lựa chọn của bạn: '
    ))
    
    
def main():
    while True: 
        try:
            choose = show_menu()
        except ValueError:
            logger.error("DỮ LIỆU PHẢI LÀ SỐ !")
            continue
        match choose:
            case 1:
                print()
                display_roster(roster)
                print()
            case 2:
                print()
                sign_player(roster)
                print()
            case 3:
                print()
                update_player_status(roster)
                print()
            case 4:
                print()
                generate_payroll_report(roster)
                print()
            case 5:
                print()
                print("Cảm ơn vì đã sử dụng chương trình !")
                print()
                logger.info("User Escape Succesful ;-;")
                break 
            case _:
                print("Lựa chọn phải từ [1 - 5] !")

if __name__ == "__main__":
    main()
    
    