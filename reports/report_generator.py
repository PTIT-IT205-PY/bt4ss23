import datetime
import colorama
from utils.score_utils import calculate_average, classify_student

colorama.init(autoreset=True)

def display_student_scores(records: list) -> None:
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, start=1):
        avg_score = calculate_average(student["scores"])
        classification = classify_student(avg_score)
        print(f"{index}. [{student['student_id']}] {student['name']:<15} | "
              f"Điểm: {str(student['scores']):<18} | "
              f"ĐTB: {avg_score:.2f} - {classification}")
    print("---------------------------------")


def export_learning_report(records: list) -> None:
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    pass_count = 0
    improve_count = 0

    for student in records:
        avg_score = calculate_average(student["scores"])
        if avg_score >= 5.0:
            pass_count += 1
        else:
            improve_count += 1

    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("learning_report.txt", "w", encoding="utf-8") as file:
        file.write("=========================================")
        file.write("           BÁO CÁO HỌC TẬP               ")
        file.write(f"Thời gian tạo: {current_time}")
        file.write("=========================================")
        file.write(f"Tổng số sinh viên: {total_students}")
        file.write(f"Số sinh viên đạt yêu cầu: {pass_count}")
        file.write(f"Số sinh viên cần cải thiện: {improve_count}")
        file.write("=========================================")

    print("--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {pass_count}")
    print(f"Số sinh viên cần cải thiện: {improve_count}")
    print(colorama.Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt")