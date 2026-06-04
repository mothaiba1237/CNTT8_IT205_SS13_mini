smart_parking = []
next_id = 1

while True:

    print("===============================")
    print("QUẢN LÝ BÃI XE - SMART PARKING")
    print("===============================")
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out (Xử lý xe ra & Tính phí)")
    print("5. Thoát chương trình")
    print("===============================")

    choice = input("Nhập lựa chọn của bạn (1-5): ")

    if choice == "1":

        plate = input("Nhập biển số xe: ").strip()

        if plate == "":
            print("[Lỗi]: Biển số không được để trống!")
            continue

        found = False

        for i in smart_parking:
            if i["plate"] == plate:
                found = True
                break

        if found:
            print("[Lỗi]: Biển số đã tồn tại trong hệ thống!")
            continue

        while True:

            vehicle_type = input("Nhập loại xe (1-Xe máy, 2-Ô tô): ")

            if not vehicle_type.isdigit():
                print("[Lỗi]: Loại xe phải là số!")
                continue

            vehicle_type = int(vehicle_type)

            if vehicle_type == 1 or vehicle_type == 2:
                break

            print("[Lỗi]: Loại xe chỉ được nhập 1 hoặc 2!")

        while True:

            entry_time = input("Nhập giờ vào: ")

            if not entry_time.isdigit():
                print("[Lỗi]: Giờ vào phải là số!")
                continue

            entry_time = int(entry_time)

            if entry_time < 0:
                print("[Lỗi]: Giờ vào không hợp lệ!")
                continue

            break

        smart_parking.append(
            {
                "id": next_id,
                "plate": plate,
                "type": vehicle_type,
                "entry_time": entry_time
            }
        )

        next_id += 1

        print("[Thành công]: Check-in thành công!")

    elif choice == "2":

        if len(smart_parking) == 0:
            print("[Thông báo]: Bãi xe hiện đang trống!")
            continue

        header = f"{'ID':<5}| {'Biển số xe':<15}| {'Loại xe':<10}| {'Giờ vào':<8}"

        print(header)
        print("-" * len(header))

        for i in smart_parking:

            vehicle_name = ""

            if i["type"] == 1:
                vehicle_name = "Xe máy"
            else:
                vehicle_name = "Ô tô"

            print(f"{i['id']:<5}| {i['plate']:<15}| {vehicle_name:<10}| {i['entry_time']:<8}")

    elif choice == "3":

        plate = input("Nhập biển số xe cần tìm: ").strip()

        found = False

        for i in smart_parking:

            if i["plate"] == plate:

                found = True

                print("Thông tin chi tiết:", i)

                break

        if found == False:
            print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")

    elif choice == "4":

        plate = input("Nhập biển số xe cần ra: ").strip()

        found = False

        for i in smart_parking:

            if i["plate"] == plate:

                found = True

                while True:

                    exit_time = input("Nhập giờ ra: ")

                    if not exit_time.isdigit():
                        print("[Lỗi]: Giờ ra phải là số!")
                        continue

                    exit_time = int(exit_time)

                    if exit_time < i["entry_time"]:
                        print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                        continue

                    break

                parking_fee = (exit_time - i["entry_time"]) * 5000

                print(f"Tổng phí phải trả: {parking_fee} VNĐ")

                smart_parking.remove(i)

                print(f"[Thành công]: Đã xóa xe ID {i['id']} thành công!")

                break

        if found == False:
            print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")

    elif choice == "5":

        print("Thoát chương trình!")
        break

    else:

        print("Lựa chọn không hợp lệ!")