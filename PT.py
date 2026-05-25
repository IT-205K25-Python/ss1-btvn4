# (1) Phân tích và Đề xuất giải pháp
# Phân tích Input/Output: 
# Dữ liệu đầu vào là Mã bệnh nhân: string, nhiệt độ cơ thể: float, nhịp tim: int
# Dữ liệu đầu ra: Mã bệnh nhân string, nhiệt độ cơ thể: float, nhịp tim: int
# Đề xuất ít nhất 2 giải pháp để ép kiểu dữ liệu (Type Casting).
# Giải pháp 1: Dùng 1 biến hứng input sau đó dùng 1 biến khác ép kiểu lại
# Giải pháp 2: Dùng 1 biến duy nhất ép kiểu ngay khi nhập input
# Lập bảng so sánh 2 giải pháp theo các tiêu chí:
# Giải pháp 1: Cần dùng đến tổng 5 biến, code dài hơn, khả năng dò lỗi mất thời gian hơn
# Giải pháp 2: Cần dùng đúng 3 biến, code ngắn hơn, khả năng khoanh vùng lỗi giảm đi.
# Chốt lựa chọn: Giải pháp nào phù hợp nhất trong môi trường bệnh viện? (Giải thích lý do)
# Giải pháp phù hợp nhất là giải pháp 2 ép kiểu ngay khi mới nhập giúp cho code ngắn hơn phạm vi biến ít đi dễ khoanh vùng lỗi và ít tốn bộ nhớ hơn

# (2) Triển khai code
# Viết source code Python hoàn chỉnh theo giải pháp đã chọn.
# Code phải chạy tốt, hiển thị thông tin rõ ràng và xác nhận kiểu dữ liệu đúng (<class 'float'> và <class 'int'>).
patient_id = input("Nhập vào mã bệnh nhân: ")
template_body = float(input("Nhập vào nhiệt độ cơ thể: "))
heart_rate = int(input("Nhập vào nhịp tim bệnh nhân: "))


print("--- KẾT QUẢ CHUẨN HOÁ DỮ LIỆU ---")
print(f"Mã bệnh nhân: {patient_id}")
print(f"Nhiệt độ cơ thể: {template_body}")
print(f"Kiểu dữ liệu hệ thống ghi nhận: {type(template_body)}")
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print(f"Kiểu dữ liệu hệ thống ghi nhận: {type(heart_rate)}")
print("------------------------------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình monitor đã sẵn sàng kết nối !")

