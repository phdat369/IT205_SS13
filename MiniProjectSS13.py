parking_car = [
    {
        "id": 1,
        "plate": "38H1-12169",
        "type": 1,
        "entry_time": 10}
]
max_id = len(parking_car)
from datetime import datetime
while True:
    choose = input("""==========================================
    QUẢN LÝ BÃI XE - SMART PARKING
==========================================
1. Check in (Đăng ký xe vào)
2. Báo cáo tồn kho (Hiển thị danh sách)
3. Tìm kiếm xe (Theo biển số)
4. Check-out (Xử lý xe ra và tính phí)
5. Thoát chương trình
==========================================
Nhập lựa chọn của bạn (1-5): """)
    if choose == "1":
        plate_car_checkin = input("Nhập biển số xe của bạn: ")
        for index,car in enumerate(parking_car):
            while car.get("plate") == plate_car_checkin:
                print("Xe với biển số này đã tồn tại trong bãi!")
                plate_car_checkin = input("Yêu cầu nhập lại biển số mới: ")
        type_car_checkin = input("Nhập loại xe của bạn: ")
        while int(type_car_checkin) != 1 and int(type_car_checkin) != 2:
                print("Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                type_car_checkin = input("Yêu cầu nhập lại loại xe: ")
        check_in_hour = datetime.now().hour
        new_car = {
            "id": max_id+1,
            "plate": plate_car_checkin,
            "type": int(type_car_checkin),
            "entry_time": check_in_hour
        }
        parking_car.append(new_car)
        print("Check-in xe thành công!")
        max_id += 1
        print()
    elif choose == "2":
        type_car = ""
        if len(parking_car) == 0:
            print("Bãi xe hiện đang trống")
        else: 
            print(f'{"ID": <5} | {"Biển số xe": <20} | {"Loại xe": <15} | {"Giờ vào": <5}')
            for index,car in enumerate(parking_car):
                if car.get("type") == 1:
                    type_car = "Xe máy"
                elif car.get("type") == 2:
                    type_car = "Ô tô"
                print(f'{car.get("id"): <5} | {car.get("plate"): <20} | {type_car: <15} | {car.get("entry_time"): <5}')
        print()
    elif choose == "3":
        search_car_by_plate = input("Nhập biển số xe cần tìm kiếm: ")
        valid = True
        for index,car in enumerate(parking_car):
            if car.get("plate") == search_car_by_plate:
                print(f"Thông tin chi tiết: {car}")
                valid = False 
                break
        if valid == True:
            print(f"Không tìm thấy biển số {search_car_by_plate} trong hệ thống!")
        print()
    elif choose == "4":
        price = 15000
        check_out_car = input("Nhập biển số xe cần ra: ")
        valid = True
        for index,car in enumerate(parking_car):
            if car.get("plate") == check_out_car:
                time_out = input("Nhập giờ ra: ")
                if int(time_out) < car.get("entry_time"):
                    print("Giờ ra phải sau hoặc bằng giờ vào!")
                    valid = False
                    break 
                print(f"Tổng phí phải trả: {(int(time_out) - car.get("entry_time"))*price} VNĐ")
                parking_car.pop(index)
                print(f"Đã xóa xe ID {car.get("id")} thành công!")
                valid = False 
                break
        if valid == True:
            print(f"Không tìm thấy biển số {check_out_car} trong hệ thống!")
        print()
    elif choose == "5":
        print("Chương trình kết thúc")
        break 
    else:
        print("Lựa chọn không hợp lệ")
        print()
