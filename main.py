#Phần 1:
#Thiết kế module:
# Module: utils/score_utils.py
# Vai trò
# Xử lý nghiệp vụ tính điểm.

# Hàm chính
# calculate_average()
# classify_student()
# Kiểu import
# from utils.score_utils import calculate_average
# Module: utils/string_utils.py
# Vai trò
# Chuẩn hóa dữ liệu tên sinh viên.

# Hàm chính
# normalize_student_names()
# Kiểu import
# import utils.string_utils as string_utils
# Module: utils/random_utils.py
# Vai trò
# Sinh mã bài tập ngẫu nhiên.

# Hàm chính
# generate_assignment_code()
# Kiểu import
# from utils.random_utils import generate_assignment_code
# Module: reports/report_generator.py
# Vai trò
# Xuất báo cáo và hiển thị danh sách sinh viên.

# Hàm chính
# display_student_scores()
# export_learning_report()
# Kiểu import
# from reports.report_generator import display_student_scores
#Thiết kế hàm:
# Thiết kế các hàm
# Hàm: calculate_average(scores)
# Input
# scores: list
# Output
# float
# Module
# utils/score_utils.py
# Pseudocode
# Nếu danh sách rỗng:
#     return 0

# Lọc các giá trị kiểu int hoặc float

# Nếu không còn điểm hợp lệ:
#     return 0

# average = sum(valid_scores) / len(valid_scores)

# return average
# Hàm: classify_student(average)
# Input
# average: float
# Output
# str
# Module
# utils/score_utils.py
# Pseudocode
# Nếu average >= 8:
#     Giỏi

# Nếu average >= 6.5:
#     Khá

# Nếu average >= 5:
#     Trung bình

# Ngược lại:
#     Yếu
# Hàm: display_student_scores(records)
# Input
# records: list
# Output
# None
# Module
# reports/report_generator.py
# Pseudocode
# Nếu records rỗng:
#     Hiển thị thông báo

# Duyệt từng sinh viên

# Gọi calculate_average()

# Gọi classify_student()

# In kết quả
# Hàm: normalize_student_names(records)
# Input
# records: list
# Output
# None
# Module
# utils/string_utils.py
# Pseudocode
# Nếu records rỗng:
#     Thông báo

# Duyệt từng sinh viên

# strip()

# split()

# join()

# title()

# In kết quả
# Hàm: generate_assignment_code()
# Input
# Không có
# Output
# str
# Module
# utils/random_utils.py
# Pseudocode
# Tạo tập ký tự:
#     A-Z + 0-9

# Random 4 ký tự

# Ghép:
#     PY-XXXX

# Trả về kết quả
# Hàm: export_learning_report(records)
# Input
# records: list
# Output
# File learning_report.txt
# Module
# reports/report_generator.py
# Pseudocode
# Nếu records rỗng:
#     thông báo

# Tính:
#     tổng sinh viên
#     đạt yêu cầu
#     cần cải thiện

# Lấy thời gian hiện tại

# Ghi file txt

# Dùng colorama in thông báo màu xanh
# Hàm: main()
# Input
# Không có
# Output
# Menu chương trình
# Module
# main.py
# Pseudocode
# while True

#     hiển thị menu

#     nhập lựa chọn

#     gọi hàm tương ứng

#     nếu 5:
#         break

#     xử lý ValueError

#Phần 2:
from colorama import init

from data.student import (
    student_records
)

from reports.report_generator import (
    display_student_scores,
    export_learning_report
)

import utils.string_utils as string_utils

from utils.random_utils import (
    generate_assignment_code
)

init(autoreset=True)


def display_menu():

    print(
        "\n===== HỆ THỐNG TIỆN ÍCH "
        "HỌC TẬP RIKKEI ACADEMY ====="
    )

    print(
        "1. Xem danh sách sinh viên "
        "và điểm trung bình"
    )

    print(
        "2. Chuẩn hóa tên sinh viên"
    )

    print(
        "3. Sinh mã bài tập ngẫu nhiên"
    )

    print(
        "4. Xuất báo cáo học tập"
    )

    print(
        "5. Thoát chương trình"
    )

    print(
        "=" * 52
    )


def main():

    while True:

        display_menu()

        try:

            choice = int(
                input(
                    "Chọn chức năng (1-5): "
                )
            )

            if choice == 1:

                display_student_scores(
                    student_records
                )

            elif choice == 2:

                string_utils.normalize_student_names(
                    student_records
                )

            elif choice == 3:

                print(
                    "\n--- SINH MÃ BÀI TẬP ---"
                )

                print(
                    "Mã bài tập của bạn là:",
                    generate_assignment_code()
                )

            elif choice == 4:

                export_learning_report(
                    student_records
                )

            elif choice == 5:

                print(
                    "Cảm ơn bạn đã sử dụng hệ thống!"
                )

                break

            else:

                print(
                    "Chức năng không hợp lệ. "
                    "Vui lòng chọn từ 1 đến 5."
                )

        except ValueError:

            print(
                "Chức năng không hợp lệ. "
                "Vui lòng chọn từ 1 đến 5."
            )
if __name__ == "__main__":
    main()