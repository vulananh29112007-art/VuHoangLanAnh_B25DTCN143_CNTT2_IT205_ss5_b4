# Input:
# - number_branch (int): số lượng chi nhánh
# - student_count (int): số học viên đi học
#
# Output:
# - In trạng thái từng lớp học
# - Báo lỗi nếu dữ liệu không hợp lệ

# bc làm
# 1. Nhập số lượng chi nhánh
# 2. Dùng vòng lặp duyệt từng chi nhánh
# 3. Mỗi chi nhánh có 2 lớp
# 4. Kiểm tra dữ liệu hợp lệ bằng while
# 5. Đánh giá trạng thái lớp học

number_branch = int(input("Nhập số lượng chi nhánh: "))

for i in range(number_branch):

    print(f"\nChi nhánh {i + 1}:")

    for j in range(2):

        while True:

            student_count = int(input(f"Nhập số học viên đi học của lớp {j + 1}: "))

            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue

            break

        if student_count == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        if student_count >= 20:
            print(f"Chi nhánh {i + 1} - Lớp {j + 1}: Lớp học ổn định")

        else:
            print(f"Chi nhánh {i + 1} - Lớp {j + 1}: Lớp cần được nhắc nhở theo dõi")