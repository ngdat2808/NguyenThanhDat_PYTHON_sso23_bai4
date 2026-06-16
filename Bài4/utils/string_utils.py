


def normalize_student_names(records):
    if not records:
        print("Hệ thống hiện tại chưa có dữ liệu Sinh viên!")
        return
    else:
        for student in records:
            raw_name = student['name'].split()

            clean_name = " ".join(raw_name).title()

            student['name'] = clean_name

            print(f"{student['student_id']}: {student['name']}")

        print(">> Đã chuẩn hóa toàn bộ tên sinh viên")