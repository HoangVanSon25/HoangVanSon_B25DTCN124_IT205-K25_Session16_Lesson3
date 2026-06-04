def validate_gender(gender_input):
    gender_clean = gender_input.strip().lower()
    if gender_clean in ["nam", "nu"]:
        return True
    return False


def validate_non_empty_string(input_string):
    if input_string.strip() == "":
        return False
    return True


def find_patient_index(patient_list, patient_id):
    id_clean = patient_id.strip().upper()
    for index, patient in enumerate(patient_list):
        if patient[0] == id_clean:
            return index
    return -1

def display_patients(patient_list):
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
        
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for i, patient in enumerate(patient_list, start=1):
        print(f"{i}. Mã: {patient[0]} | Tên: {patient[1]:<13} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")


def add_patient(patient_list):
    id_patient = input("Nhập mã bệnh nhân: ").strip().upper()
    if not validate_non_empty_string(id_patient):
        print("Mã bệnh nhân không được để trống!")
        return
        
    if find_patient_index(patient_list, id_patient) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    name_input = input("Nhập tên bệnh nhân: ")
    if not validate_non_empty_string(name_input):
        print("Tên bệnh nhân không được để trống!")
        return
    name_patient = name_input.strip().title()

    while True:
        gender_patient = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(gender_patient):
            gender_to_save = gender_patient.strip().lower().capitalize()
            break
        else:
            print("\nGiới tính không hợp lệ, vui lòng nhập lại!")

    diagnosis_input = input("Nhập chẩn đoán bệnh: ")
    if not validate_non_empty_string(diagnosis_input):
        print("Chẩn đoán bệnh không được để trống!")
        return

    diagnosis_patient = diagnosis_input.strip().capitalize()

    patient_list.append([id_patient, name_patient, gender_to_save, diagnosis_patient])
    print("\nTiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    id_patient = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if not validate_non_empty_string(id_patient):
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, id_patient)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {id_patient}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")
    
    new_diagnosis_input = input("Nhập chẩn đoán mới: ")
    if not validate_non_empty_string(new_diagnosis_input):
        print("Chẩn đoán bệnh không được để trống!")
        return
        
    patient_list[index][3] = new_diagnosis_input.strip().capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(patient_list):

    disease_name = input("Nhập từ khóa tên bệnh: ").strip()
    if not validate_non_empty_string(disease_name):
        print("Từ khóa tìm kiếm không được để trống!")
        return

    found_patients = [
        patient for patient in patient_list 
        if disease_name.lower() in patient[3].lower()
    ]

    if not found_patients:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        print("Kết quả tìm kiếm:")
        for i, patient in enumerate(found_patients, start=1):
            print(f"{i}. Mã: {patient[0]} | Tên: {patient[1]:<13} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")

    print(f"\nCó tổng cộng {len(found_patients)} bệnh nhân mắc bệnh liên quan đến '{disease_name}'.")

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

while True:
    choose = input("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1: Hiển thị danh sách bệnh nhân
2: Tiếp nhận bệnh nhân mới
3: Cập nhật chẩn đoán bệnh theo mã BN
4: Tìm kiếm và thống kê theo tên bệnh
5: Thoát chương trình
===========================================
Nhập lựa chọn của bạn: """).strip()

    match choose:
        case "1":
            display_patients(patients)
        case "2":
            print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
            add_patient(patients)
        case "3":
            print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
            update_diagnosis(patients)
        case "4":
            print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
            search_by_disease(patients)
        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")