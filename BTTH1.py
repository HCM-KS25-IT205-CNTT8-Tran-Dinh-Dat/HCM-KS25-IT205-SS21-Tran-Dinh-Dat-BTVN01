

menu = """
========== VÍ MOMO GIẢ LẬP ==========

1. Nạp tiền vào ví
2. Chuyển tiền
3. Xem số dư hiện tại
4. Thoát chương trình 

===============================================
"""

while True:
    print(menu)
    choice = input("Mời bạn chọn chức năng(1-4): ")
    match choice:
        case "1":
            print("Bạn chọn chức năng 1")
        case "2":
            print("Bạn chọn chức năng 2")
        case "3":
            print("Bạn chọn chức năng 3")
        case "4":
            print("Cảm ơn bạn đã sử dụng dịch vụ")
            break
        case _:
            print("Lựa chọn không hợp lệ!Vui lòng chọn từ (1-4)")
            