# String là kiểu dữ liệu bất biến (Immutable),Chuỗi gốc vẫn giữ nguyên vì giá trị trả về từ strip() không được lưu lại
# nên sửa thành raw_diagnosis = raw_diagnosis.strip().title()
# extend() nhận vào một iterable (đối tượng có thể duyệt từng phần tử)
# Đó chính là nguyên nhân xuất hiện các ký tự nằm rời rạc trong kết quả
# append() thêm toàn bộ đối tượng vào cuối danh sách dưới dạng một phần tử duy nhất
patient_diagnoses = ["Sốt Xuất Huyết"]
def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    current_list.append(raw_diagnosis)
    return current_list
new_diagnosis = "  viEm phE QUan  "
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)