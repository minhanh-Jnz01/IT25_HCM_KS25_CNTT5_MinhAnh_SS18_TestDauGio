inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def show_inventory(inventory_list):
    if not inventory_list:
        print("Kho hàng hiện đang trống!")
    else:
        print("-----Danh sách kho hàng----")
        print(f"{'ID':<5} |{'Tên hàng hóa':<25} |{'Số lượng tồn':<15}")
        print("-"*50)
        for i in inventory_list:
            print(f"{i['id']:<5} |{i['name']:<25} |{i['quantity']:<15}")

def add_item(inventory_list):
    print("-----Nhập hàng hóa mới----")
    while True:
        new_id = input("Nhập mã hàng hóa: ")
        if len(new_id) == 0:
            print("Không được để trống")
            continue
        for i in inventory_list:
            if i['id'] == new_id:
                print("Mã hàng hóa đã tồn tại!")
                continue
        break

    while True:
        new_name = input("Nhập tên sản phẩm: ")
        if len(new_name) == 0:
            print("Tên sản phẩm không được để trống! ")
            continue
        break

    while True: 
        new_quantity = int(input("Nhập vào số lượng tồn kho: "))
        if new_quantity <= 0:
            print(" Số lượng nhập kho phải là số nguyên lớn hơn 0")
            continue
        break
    new_item = {
        'id': new_id, 'name': new_name, 'quantity': new_quantity
    }        
    inventory_list.append(new_item)
    print("Thêm hàng hóa vào kho thành công!")

def update_quantity(inventory_list):
    print("-----Cập nhật số lượng tồn kho----")
    while True:
        new_id = input("Nhập mã hàng hóa: ")
        if len(new_id) == 0:
            print("Không được để trống")
            continue
        for i in inventory_list:
            if i['id'] != new_id:
                print("Không tìm thấy!")
                break
            if i['id'] == new_id:
                ud_quantity = int(input(f"Nhập vào số lượng tồn kho mới(số lượng hiện tại: {i['quantity']}): "))
                if ud_quantity <= 0:
                    print(" Số lượng nhập kho phải là số nguyên lớn hơn 0")
                    continue
                else: 
                    i['quantity'] = ud_quantity
                    print("Cập nhật số lượng thành công!")
                    break
        break


while True:
    print("""
    ========================================
        QUẢN LÝ KHO HÀNG - GROCERY STORE
    ========================================
    1. Xem danh sách hàng tôn kho
    2. Nhập thêm hàng hóa mới
    3. Cập nhật sô lượng tôn kho theo ID
    4. Thoát chương trình
    """)

    choice = input(" >>> Nhập vào lựa chọn: ")

    match choice:
        case "1":
            show_inventory(inventory)
        case "2":
            add_item(inventory)
        case "3":
            update_quantity(inventory)
        case "4":
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không tồn tại! ")
            continue