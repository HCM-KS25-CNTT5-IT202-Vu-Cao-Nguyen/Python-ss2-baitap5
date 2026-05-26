# =========================================================
# HỆ THỐNG KIOSK KHÁM BỆNH - CLI VERSION
# Chức năng:
# 1. Thu thập thông tin bệnh nhân
# 2. Phân luồng y khoa (Triage)
# 3. Tính tạm ứng viện phí
# 4. In phiếu khám + log hệ thống
# =========================================================


# =========================================================
# INPUT DATA
# Prompt được thiết kế rõ ràng để hạn chế nhập sai
# =========================================================

patient_name = input(
    "Nhập họ và tên bệnh nhân (VD: Nguyen Van A): "
)

patient_age = int(input(
    "Nhập tuổi bệnh nhân bằng số nguyên (VD: 25): "
))

spo2_level = float(input(
    "Nhập chỉ số SpO2 (%) từ 0-100 (VD: 97): "
))

heart_rate = int(input(
    "Nhập nhịp tim (nhịp/phút) (VD: 80): "
))

has_insurance = input(
    "Bạn có thẻ BHYT không? (Chỉ nhập 'yes' hoặc 'no'): "
).lower()


# =========================================================
# TRIAGE - PHÂN LUỒNG Y KHOA
# RED:
#   - SpO2 < 90
#   - Heart Rate > 120
#
# YELLOW:
#   - SpO2 từ 90 -> 95
#   - Heart Rate từ 100 -> 120
#
# GREEN:
#   - Các trường hợp còn lại
# =========================================================

if spo2_level < 90 or heart_rate > 120:
    triage_level = "ĐỎ - CẤP CỨU KHẨN"

elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_level = "VÀNG - THEO DÕI SÁT"

else:
    triage_level = "XANH - KHÁM THƯỜNG"


# =========================================================
# VIỆN PHÍ
# Cơ bản: 500000 VNĐ
#
# Miễn phí:
#   - Dưới 6 tuổi
#   - Từ 80 tuổi trở lên
#
# Giảm 50%:
#   - Có BHYT
#
# Thu đủ:
#   - Các trường hợp còn lại
# =========================================================

basic_fee = 500000

if patient_age < 6 or patient_age >= 80:
    final_fee = 0

elif has_insurance == "yes":
    final_fee = basic_fee * 0.5

else:
    final_fee = basic_fee


# =========================================================
# ELECTRONIC MEDICAL RECEIPT
# =========================================================

print("\n")
print("=" * 60)
print("PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("=" * 60)

print(f"Họ và tên bệnh nhân : {patient_name}")
print(f"Tuổi                : {patient_age}")
print(f"SpO2                : {spo2_level}%")
print(f"Nhịp tim            : {heart_rate} nhịp/phút")
print(f"Có BHYT             : {has_insurance}")

print("-" * 60)

print(f"KẾT QUẢ PHÂN LUỒNG  : {triage_level}")

print("-" * 60)

print(f"TẠM ỨNG VIỆN PHÍ    : {final_fee:,.0f} VNĐ")

print("=" * 60)


# =========================================================
# SYSTEM LOG
# In tên biến + kiểu dữ liệu để kiểm tra hệ thống
# =========================================================

print("\n")
print("=" * 60)
print("SYSTEM LOG")
print("=" * 60)

print(f"patient_name  = {patient_name} | {type(patient_name)}")
print(f"patient_age   = {patient_age} | {type(patient_age)}")
print(f"spo2_level    = {spo2_level} | {type(spo2_level)}")
print(f"heart_rate    = {heart_rate} | {type(heart_rate)}")
print(f"has_insurance = {has_insurance} | {type(has_insurance)}")
print(f"triage_level  = {triage_level} | {type(triage_level)}")
print(f"final_fee     = {final_fee} | {type(final_fee)}")

print("=" * 60)