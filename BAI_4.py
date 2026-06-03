student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def calculate_average(student):
    return (student['math'] + student['physics'] + student['chemistry']) / 3


def validate_score(score_input):
    return 0 <= score_input <= 10

def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, start=1):
        dtb = calculate_average(student)
        
        if dtb >= 8.0:
            rank = "Giỏi"
        elif dtb >= 6.5:
            rank = "Khá"
        elif dtb >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu"
            
        print(f"{index}. [{student['student_id']}] {student['name']:<15} | "
              f"Toán: {student['math']:<4.1f} | Lý: {student['physics']:<4.1f} | "
              f"Hóa: {student['chemistry']:<4.1f} | ĐTB: {dtb:<5.2f} - {rank}")
    print("---------------------------")

def update_student_score(records):
    search_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    
    target_student = None
    for student in records:
        if student['student_id'] == search_id:
            target_student = student
            break
            
    if target_student is None:
        print(f"Không tìm thấy sinh viên mang mã {search_id} trong hệ thống!")
        return

    print(f"--> Đang chỉnh sửa điểm của sinh viên: {target_student['name']}")
    print("Chọn môn học muốn cập nhật:\n1. Toán\n2. Lý\n3. Hóa")
    subject_choice = input("Nhập lựa chọn của bạn (1-3): ").strip()
    
    match subject_choice:
        case "1": subject_key = "math"; subject_name = "Toán"
        case "2": subject_key = "physics"; subject_name = "Lý"
        case "3": subject_key = "chemistry"; subject_name = "Hóa"
        case _:
            print("Lựa chọn môn học không hợp lệ!")
            return

    while True:
        try:
            new_score = float(input(f"Nhập điểm môn {subject_name} mới: "))
            if validate_score(new_score):
                break
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        except ValueError:
            print("Sai định dạng! Điểm số phải là một số thực.")

    target_student[subject_key] = new_score
    print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{target_student['name']}' thành {new_score:.1f}.")

def find_topstudent(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    top_student = records[0]
    high_score = calculate_average(top_student)

    for student in records[1:]:
        current_gpa = calculate_average(student)
        if current_gpa > high_score:
            high_score = current_gpa
            top_student = student

    print("\n--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {top_student['name']} (Mã: {top_student['student_id']})")
    print(f" Điểm Trung Bình: {high_score:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")
while True:
    choice  = input("""
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê (Đỗ/Trượt)
4. Tìm sinh viên Thủ khoa
5. Thoát chương trình
======================================================
Chọn chức năng (1-5): 

""")
    match choice:
            case "1":
                display_grades(student_records)
            case "2":
                update_student_score(student_records)
            case "3":
                update_student_score(student_records)
            case "4":
                find_topstudent(student_records)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Vui long chon 1 - 5")