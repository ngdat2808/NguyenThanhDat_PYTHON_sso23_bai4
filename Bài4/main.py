from reports.report_generator import display_student_scores, export_learning_report
from data.students import student_records
from utils.string_utils import normalize_student_names
from utils.random_ultils import generate_assignment_code


while True:
    choice = input("""
===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====
1. Xem danh sách sinh viên và điểm trung bình
2. Chuẩn hóa tên sinh viên
3. Sinh mã bài tập ngẫu nhiên
4. Xuất báo cáo học tập
5. Thoát chương trình
====================================================
Chọn chức năng (1-5): """)
    match choice:
        case '1':
            display_student_scores(student_records)
        case '2':
            normalize_student_names(student_records)
        case '3':
            generate_assignment_code()
        case '4':
            export_learning_report(student_records)
        case '5':
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại (1-5): ")
