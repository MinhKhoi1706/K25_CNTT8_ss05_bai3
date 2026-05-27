# branch_count = int(input("Nhập số lượng chi nhánh: "))
# class_count = int(input("Nhập số lớp học của môi chi nhánh: "))
# total_students = 0

# for branch in range(1, branch_count + 1):
    
#     print(f"\nChi nhánh {branch}")

#     for classroom in range(1, class_count + 1):
#         student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
#         total_students += student_count
        
#     print(f"Chi nhánh {branch}: {total_students} học viên")
    
'''
total_students được khai báo ngoài vòng lặp nên không reset khi sang chi nhánh mới, làm dữ liệu bị cộng dồn giữa các chi nhánh.
'''

# Sửa lỗi

branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):

    total_students = 0

    print(f"\nChi nhánh {branch}")

    for classroom in range(1, class_count + 1):

        student_count = int(
            input(f"Nhập số học viên lớp {classroom}: ")
        )

        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")