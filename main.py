import sys
from data.students import student_records
from utils.string_utils import normalize_student_names
from utils.random_utils import generate_assignment_code
import reports.report_generator as report


def display_menu() -> None:
    print("===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====")
    print("1. Xem danh sách sinh viên và điểm trung bình")
    print("2. Chuẩn hóa tên sinh viên")
    print("3. Sinh mã bài tập ngẫu nhiên")
    print("4. Xuất báo cáo học tập")
    print("5. Thoát chương trình")
    print("====================================================")


while True:
    display_menu()
    try:
        user_input = input("Chọn chức năng (1-5): ").strip()
        choice = int(user_input)
    except ValueError:
        print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")
        continue

    if choice == 1:
        report.display_student_scores(student_records)
    elif choice == 2:
        normalize_student_names(student_records)
    elif choice == 3:
        code = generate_assignment_code()
        print("--- SINH MÃ BÀI TẬP ---")
        print(f"Mã bài tập của bạn là: {code}")
    elif choice == 4:
        report.export_learning_report(student_records)
    elif choice == 5:
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        sys.exit(0)
    else:
        print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")