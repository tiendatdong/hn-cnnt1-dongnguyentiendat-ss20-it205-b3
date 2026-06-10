import logging
import sys

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s"
)
logger = logging.getLogger(__name__)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

def display_matches(match_list):
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        logger.info("User viewed the match list (empty).")
        return
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print("Mã trận   | Đội A           | Đội B           | Tỷ số   | Trạng thái")
    print("----------------------------------------------------------------------")
    for match in match_list:
        try:
            print(f"{match['match_id']:<10}| {match['team_a']:<15}| {match['team_b']:<15}| "
                  f"{match['score_a']}-{match['score_b']:<5}| {match['status']}")
        except KeyError as e:
            logger.error(f"Missing key in match data: {e}")
    logger.info("User viewed the match list.")

def add_match(match_list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logger.warning("User tried to add a match with empty match ID.")
        return
    if any(m["match_id"] == match_id for m in match_list):
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        logger.warning(f"Match ID {match_id} already exists.")
        return
    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()
    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logger.warning("User tried to add a match with empty team name.")
        return
    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logger.info(f"Match {match_id} added successfully")

def update_score(match_list):
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    match = next((m for m in match_list if m["match_id"] == match_id), None)
    if not match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logger.warning(f"User tried to update non-existing match {match_id}")
        return
    print(f"Trận đấu: {match['team_a']} vs {match['team_b']} ({match['status']})")
    while True:
        try:
            score_a = int(input("Nhập điểm Đội A: "))
            if score_a < 0:
                logger.error(f"Negative score input detected: {score_a}")
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                continue
            break
        except ValueError as e:
            logger.error(f"Invalid score input. Error: {e}")
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
    while True:
        try:
            score_b = int(input("Nhập điểm Đội B: "))
            if score_b < 0:
                logger.error(f"Negative score input detected: {score_b}")
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                continue
            break
        except ValueError as e:
            logger.error(f"Invalid score input. Error: {e}")
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
    match["score_a"] = score_a
    match["score_b"] = score_b
    if score_a == 0 and score_b == 0:
        confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        match["status"] = "Completed" if confirm == "y" else "Pending"
    else:
        match["status"] = "Completed"
    print(f"Thành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logger.info(f"Match {match_id} score updated successfully")

def determine_winner(match):
    if match["status"] != "Completed":
        return "Not Started"
    if match["score_a"] > match["score_b"]:
        return match["team_a"]
    elif match["score_b"] > match["score_a"]:
        return match["team_b"]
    else:
        return "Draw"

def generate_report(match_list):
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed_matches = [m for m in match_list if m["status"] == "Completed"]
    if not completed_matches:
        print("Chưa có trận đấu nào hoàn thành.")
        print("Tổng số trận đã hoàn thành: 0")
        return
    for m in completed_matches:
        winner = determine_winner(m)
        print(f"{m['match_id']}: {m['team_a']} {m['score_a']}-{m['score_b']} {m['team_b']} | Kết quả: {winner}")
    print(f"Tổng số trận đã hoàn thành: {len(completed_matches)}")
    logger.info("User generated tournament report.")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_matches(matches)
        elif choice == "2":
            add_match(matches)
        elif choice == "3":
            update_score(matches)
        elif choice == "4":
            generate_report(matches)
        elif choice == "5":
            print("Đang thoát chương trình...")
            logger.info("System closed by user.")
            sys.exit()
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5.")
            logger.warning("Invalid menu choice selected.")

if __name__ == "__main__":
    main()
