from utils.score_utils import calculate_average
from datetime import datetime

def display_student_scores(records):
    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, start=1):
        scores_list = student.get("scores", [])
        avg, rank = calculate_average(scores_list)
        print(
            f"{index}. [{student['student_id']}] {student['name']:<15} | Điểm: {str(scores_list):<15} | ĐTB: {round(avg, 2)} - {rank}"
        )


def export_learning_report(records):
    print("--- XUẤT BÁO CÁO HỌC TẬP ---")
    count_achieved = 0
    count_not_achieved = 0
    for index, student in enumerate(records, start=1):
        scores_list = student.get("scores", [])
        avg, rank = calculate_average(scores_list)

        if avg >= 5:
            count_achieved += 1
        else:
            count_not_achieved += 1
    
    print(f"Tổng số sinh viên: {len(records)}")
    print(f"Số sinh viên đạt yêu cầu: {count_achieved}")
    print(f"Số sinh viên cần cải thiện: {count_not_achieved}")
    
    # Lấy thời gian hiện tại để đưa vào báo cáo
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("learning_report.txt", "w", encoding="utf-8") as f:
        f.write(f"Thời gian tạo báo cáo: {current_time}\n")
        f.write(f"Tổng số sinh viên: {len(records)}\n")
        f.write(f"Số sinh viên đạt yêu cầu: {count_achieved}\n")
        f.write(f"Số sinh viên cần cải thiện: {count_not_achieved}\n")
        f.write(">> Đã xuất báo cáo ra file learning_report.txt\n")
