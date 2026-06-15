students = []
def input_non_empty(message):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("khong duoc de trong")

def input_score(subject):
    while True:
        try:
            score = float(input(f"Nhap diem {subject}:"))
            if 0 <= score <= 10:
                return score
            else:
                print("điểm phải nằm trong khoảng 0 -> 10")
        except:
            print("vui lòng nhập đúng")
    
def calculate_avg(toan,ly,hoa):
    return round((toan + ly + hoa) /3,2)

def classify(avg):
    if avg < 5 :
        return "yếu"
    elif 5 >= avg < 7:
        return "Trung bình"
    elif 7 >= avg < 8:
        return "Khá"
    else:
        return "Giỏi"

def find_by_id(ma_sv):
    for sv in students:
        if sv["id"] == ma_sv:
            return sv
    return None

def display_students():
    if not students:
        print("Danh sách trống")
        return
    
    print("Danh sách sinh viên")
    print(f"{"ID":<10} {"Tên":<20} {"Toán":<10} {"Lý":<10} {"Hóa":<10}{'TB':<10}{'Xếp loại':<15}")
    
    for sv in students:
        print(f"{sv['id']:<10} {sv['name']:<20} {sv['toan']:<10} {sv['ly']:<10} {sv['hoa']:<10} {sv['avg']:<10} {sv['rank']:<15}")
        
def add_student():
    ma = input_non_empty("Nhập mã sv: ")
    if find_by_id(ma):
        print("Mã SV đã tồn tại!")
        return
    
    name = input_non_empty("Nhập tên SV: ")
    toan = input_score("Toán")
    ly = input_score("Lý")
    hoa = input_score("Hóa")
    avg = calculate_avg(toan, ly, hoa)
    rank = classify(avg)
    
    students.append({
        "id": ma,
        "name": name,
        "toan": toan,
        "ly": ly,
        "hoa": hoa,
        "avg": avg,
        "rank": rank
    })

    print(" Thêm sinh viên thành công!")
    
def update_student():
    ma = input_non_empty("Nhập mã sv cấn sửa: ")
    sv = find_by_id(ma)
    
    if not sv:
        print("không tìm thấy sv")
        return
    
    sv["toan"] = input_score("Toán")
    sv["ly"] = input_score("Ly")
    sv["hoa"] = input_score("Hoa")
    sv["avg"] = calculate_avg(sv["toan"], sv["ly"], sv["hoa"])
    sv["rank"] = classify(sv["avg"])
    print("Cập nhật thành công")
    
def delete_student():
    ma = input("Nhập mã SV cần xóa: ")
    sv = find_by_id(ma)
    
    if not sv:
        print("Không tìm thấy")
        return
    
    confirm = input("Bạn có chắc muốn xóa?  (Có/Không)")
    if confirm.lower() == "Có":
        students.remove(sv)
        print("Đã xóa")
    else:
        print("Đã hủy")
        
def search_student():
    choice = input("tìm theo (1. Mã | 2. Tên)")
    
    if choice == 1:
        ma = input("Chọn mã sv cần tìm kiếm")
        sv = find_by_id(ma)
        
        if sv :
            print(sv)
        else:
            print("Không tìm thấy")
    else:
        keyword = input("Nhập tên: ").lower()
        result = [sv for sv in students if keyword in sv["name"].lower()]
        if result:
            for sv in result:
                print(sv)
        else:
            print(" Không tìm thấy!")      
            
def statistics():
    gioi = kha = tb = yeu = 0
    for sv in students:
        if sv["rank"] == "Giỏi":
            gioi += 1
        elif sv["rank"] == "Khá":
            kha += 1
        elif sv["rank"] == "Trung bình":
            tb += 1
        else:
            yeu += 1

    print("===== THỐNG KÊ =====")
    print(f"Giỏi: {gioi}")
    print(f"Khá: {kha}")
    print(f"Trung bình: {tb}")
    print(f"Yếu: {yeu}")  
    
def menu():
    while True:
        print("\n====== MENU ======")
        print("1. Hiển thị danh sách")
        print("2. Thêm sinh viên")
        print("3. Cập nhật điểm")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm")
        print("6. Thống kê")
        print("7. Thoát")

        choice = input("Chọn: ")

        if choice == "1":
            display_students()
        elif choice == "2":
            add_student()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            search_student()
        elif choice == "6":
            statistics()
        elif choice == "7":
            print(" Thoát chương trình")
            break
        else:
            print(" Lựa chọn không hợp lệ!")
menu()
        