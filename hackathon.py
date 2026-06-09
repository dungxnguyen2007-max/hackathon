list_supplier = [{
    "id": "NCC001",
    "company_name": "Cong Ty Nhua Binh Minh",
    "product": "Ong nhua PVC",
    "total_delivery": 5000,
    "defective": 150,
    "error_rate": 3.0,
    "rating": "Dat chuan"
}]


def menu():
    return input('''
    1. Hiển thị danh sách nhà cung cấp
    2. Thêm nhà cung cấp mới
    3. Cập nhật dữ liệu kiểm hàng
    4. Xóa nhà cung cấp
    5. Tìm kiếm nhà cung cấp
    6. Thống kê chất lượng nguồn cung
    7. Thoát chương trình

    Nhập lựa chọn của bạn: ''')


def display_supplier(data):
    print("\nMã NCC | Tên công ty | Mặt hàng | Tổng giao | Hàng lỗi | Tỷ lệ lỗi | Hạng")
    for value in data:
        print(
            f"{value['id']} | "
            f"{value['company_name']} | "
            f"{value['product']} | "
            f"{value['total_delivery']} | "
            f"{value['defective']} | "
            f"{value['error_rate']}% | "
            f"{value['rating']}"
        )


def tinh_ty_le_loi(total_delivery, defective):
    error_rate = round((defective / total_delivery) * 100, 2)

    if error_rate < 1:
        rating = "Xuat sac"
    elif error_rate < 5:
        rating = "Dat chuan"
    elif error_rate < 10:
        rating = "Canh bao"
    else:
        rating = "Rui ro"

    return error_rate, rating


def check_id():
    while True:
        supplier_id = input("Nhập mã NCC: ").strip().upper()

        if not supplier_id:
            print("Mã NCC không được để trống")
            continue

        break

    for value in list_supplier:
        if value["id"] == supplier_id:
            return value, supplier_id

    return {}, supplier_id


def check_int(content):
    while True:
        data = input(f"Nhập {content}: ").strip()

        if not data:
            print("Không được để trống")
            continue

        if not data.isdigit():
            print("Phải nhập số nguyên")
            continue

        return int(data)


def add_supplier():
    supplier, supplier_id = check_id()

    if supplier:
        print("Mã NCC đã tồn tại")
        return

    supplier["id"] = supplier_id

    while True:
        company_name = input("Nhập tên công ty: ").strip()

        if not company_name:
            print("Tên công ty không được để trống")
            continue

        supplier["company_name"] = company_name
        break

    while True:
        product = input("Nhập mặt hàng chính: ").strip()

        if not product:
            print("Mặt hàng không được để trống")
            continue

        supplier["product"] = product
        break

    while True:
        total_delivery = check_int("tổng số lượng giao")

        if total_delivery <= 0:
            print("Tổng giao phải lớn hơn 0")
            continue

        break

    while True:
        defective = check_int("số lượng hàng lỗi")

        if defective > total_delivery:
            print("Hàng lỗi không được lớn hơn tổng giao")
            continue

        break

    supplier["total_delivery"] = total_delivery
    supplier["defective"] = defective

    supplier["error_rate"], supplier["rating"] = tinh_ty_le_loi(
        total_delivery,
        defective
    )

    list_supplier.append(supplier)

    print("Thêm nhà cung cấp thành công")


def update_supplier():
    supplier = check_id()[0]

    if not supplier:
        print("Không tìm thấy nhà cung cấp")
        return

    while True:
        product = input("Nhập mặt hàng mới: ").strip()

        if not product:
            print("Không được để trống")
            continue

        supplier["product"] = product
        break

    while True:
        total_delivery = check_int("tổng số lượng giao")

        if total_delivery <= 0:
            print("Phải lớn hơn 0")
            continue

        break

    while True:
        defective = check_int("số lượng hàng lỗi")

        if defective > total_delivery:
            print("Hàng lỗi không hợp lệ")
            continue

        break

    supplier["total_delivery"] = total_delivery
    supplier["defective"] = defective

    supplier["error_rate"], supplier["rating"] = tinh_ty_le_loi(
        total_delivery,
        defective
    )

    print("Cập nhật thành công")


def delete_supplier():
    supplier = check_id()[0]

    if not supplier:
        print("Không tìm thấy nhà cung cấp")
        return

    while True:
        confirm = input(
            "Bạn có chắc muốn xóa nhà cung cấp này không? (Y/N): "
        ).strip().upper()

        if confirm == "Y":
            list_supplier.remove(supplier)
            print("Xóa thành công")
            return

        elif confirm == "N":
            print("Đã hủy thao tác")
            return

        else:
            print("Dữ liệu không hợp lệ")


def find_supplier():
    choice = input('''
    1. Tìm theo mã
    2. Tìm theo tên

    Chọn: ''')

    if choice == "1":
        supplier = check_id()[0]

        if not supplier:
            print("Không tìm thấy")
            return

        display_supplier([supplier])

    elif choice == "2":
        name = input("Nhập tên công ty: ").strip().lower()

        find_list = []

        for value in list_supplier:
            if name in value["company_name"].lower():
                find_list.append(value)

        if not find_list:
            print("Không tìm thấy")
            return

        display_supplier(find_list)


def thong_ke():
    result = {
        "Xuat sac": 0,
        "Dat chuan": 0,
        "Canh bao": 0,
        "Rui ro": 0
    }

    for value in list_supplier:
        result[value["rating"]] += 1

    print("\nTHỐNG KÊ")

    for key, value in result.items():
        print(f"{key}: {value}")


def main():
    while True:
        choice = menu()

        if choice.isdigit():
            choice = int(choice)

            match choice:
                case 1:
                    display_supplier(list_supplier)

                case 2:
                    add_supplier()

                case 3:
                    update_supplier()

                case 4:
                    delete_supplier()

                case 5:
                    find_supplier()

                case 6:
                    thong_ke()

                case 7:
                    print("Kết thúc chương trình")
                    break

                case _:
                    print("Lựa chọn không hợp lệ")

        else:
            print("Lựa chọn không hợp lệ")


main()