import random

patient_name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính (Nam/Nữ): ")
birth_year_input = input("Nhập năm sinh (VD: 2005): ")
phone_number = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptom = input("Nhập triệu chứng ban đầu: ")
fee_input = input("Nhập chi phí khám (VD: 150000.5): ")

birth_year = int(birth_year_input)
consultation_fee = float(fee_input)

random_number = random.randint(100, 999)
patient_id = f"BN{birth_year}{random_number}"

print("\n======================================")
print("        THẺ BỆNH NHÂN ĐIỆN TỬ         ")
print("======================================")

print(f"Mã bệnh nhân: {patient_id}")
print(f"Tên bệnh nhân: {patient_name}")
print(f"Giới tính: {gender}")
print(f"Năm sinh: {birth_year}")
print(f"Số điện thoại: {phone_number}")
print(f"Email: {email}")
print(f"Triệu chứng: {symptom}")
print(f"Chi phí khám: {consultation_fee}")




print("patient_name ->", type(patient_name))
print("gender ->", type(gender))
print("birth_year ->", type(birth_year))
print("phone_number ->", type(phone_number))
print("email ->", type(email))
print("symptom ->", type(symptom))
print("consultation_fee ->", type(consultation_fee))
print("patient_id ->", type(patient_id))

print("\n✔ Hệ thống đã chuẩn hóa dữ liệu thành công!")