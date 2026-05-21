"""
- Lỗi bẫy: Bỏ trống ("").
- Cách xử lý: Dùng toán tử == để bắt bẫy. 
- Luồng chạy: Dính bẫy -> in Cảnh báo -> dùng continue ngắt ngang, nhảy sang người tiếp theo luôn.
"""

print("--- NHẬP LIỆU NHÂN SỰ ---")

# Lặp 3 lần
for i in range(1, 4):
    print(f"\nNhân sự thứ {i}:")
    
    # 1. Lấy dữ liệu
    emp_code = input("Nhập Mã NV: ")
    emp_name = input("Nhập Tên: ")
    department = input("Nhập Phòng ban: ")

    # 2. Bắt bẫy 
    if emp_code == "" or emp_code == " " or emp_name == "" or emp_name == " ":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue
        
    # 3. In phiếu 
    print("-> PHIẾU HỒ SƠ ĐIỆN TỬ:")
    print(f"Mã NV: {emp_code}")
    print(f"Tên: {emp_name}")
    print(f"Phòng: {department}")