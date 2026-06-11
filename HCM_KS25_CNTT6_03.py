

list_client = []




def menu():
    print("===============================\n"
          "1. Hiển thị danh sách khách hàng\n"
          "2. Đăng ký khách hàng mới\n"
          "3. Cập nhật thông tin giao dịch\n"
          "4. Xóa dữ liệu khách hàng\n"
          "5. Tìm kiếm khách hàng\n"
          "6. Thống kê phân hạng thành viên\n"
          "7. Phân hạng khách hàng tự động\n"
          "8. Thoát chương trình\n"
          "================================\n")
    

def get_validate_input(prompt: str, input_type: str = "string"):
    while True:
        user_input = input(prompt)
        if not user_input:
            print("Dữ liệu không được để trống, Nhập lại!")
            continue
        
        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số nguyên dương!")
                    continue
                return value
            except ValueError:
                    print("Dữ liệu không hợp lệ, Nhập lại!")
                    continue
        return user_input      





def show_client():
    if not list_client:
        print("Danh sách hiện đang rỗng!")
        return
    print("--- DANH SÁCH KHÁCH HÀNG ---")
    print(f"{'STT'} |{'Mã định danh khách hàng'} | {'Họ và tên khách hàng'} | {'Số điện thoại liên hệ'} | {'Tổng chi tiêu tích lũy (VNĐ)'} | {'Số lần đã mua hàng'} | {'Tỷ lệ chiết khấu ưu đãi'} | {'Hạng thành viên'}")
    for index, value in enumerate(list_client, start = 1):
        print(f"{index}| {value.get('id'):<5} | {value.get('name'):<20} | {value.get('phone'):<20} | {value.get('spending'):<20} | {value.get('clientbuy')} ")



def register_client():
    while True:
        id = get_validate_input("Nhập vào mã định danh khách hàng: ")
        for item in list_client :
            if (id.lower() == item.get("id").lower()):
                print("Mã khách hàng đã bị trùng!Vui lòng nhập lại")
                break
        else:
                name = get_validate_input("Nhập vào tên khách hàng: ")
                phone = get_validate_input("Nhập vào số điện thoại: ")
                spending = get_validate_input("Nhập vào tổng chi tiêu: ", "int")
                clientbuy = get_validate_input("Nhập vào số lần đã mua hàng: ", "int")
        new_list = {
                "id": id,
                "name":name,
                "phone": phone,
                "spending": spending,
                "clientbuy" : clientbuy
        }

        list_client.append(new_list)
        print("Đã thêm thành công khách hàng mới")
        break


# def rank_client():
#     if add_spending < 5000000:
#         return("Đồng")
#     elif add_spending < 150000000:
#         return("Bạc")
#     elif add_spending < 30000000:
#         return("Vàng")
#     else:
#         return("Kim cương")



def update_client():
    if not list_client:
        print("Danh sách khách hàng đang rỗng!")
        return
    id_update = get_validate_input("Nhập vào mã khách hàng cần cập nhật: ")
    for item in list_client:
        if (id_update.lower() == item.get("id").lower()):
            print("Đã tìm thấy, hãy nhập thông tin mới!")
            name_client = get_validate_input("Nhập vào tên: " )
            phone_client = get_validate_input("Nhập vào số điện thoại : ", "int")
            speding_client= get_validate_input("Nhập vào tổng số chi tiêu : ", "int")
            buy_client = get_validate_input("Nhập vào số lần mua hàng: ", "int")

            item["name"] = name_client
            item["phone"] = phone_client
            item["speding"] = speding_client
            item["clientbuy"] = buy_client
            print("Đã tiến hành cập nhật!")
            break
    else:
        print("Không thấy khách hàng!")
    


def remove_client():
    if not list_client:
        print("Danh sách khách hàng rỗng!")
        return
    id_delete = get_validate_input("Nhập vào mã khách hàng cần xóa: ")
    for item in list_client:
        if (id_delete.lower() == item.get("id").lower()):
            list_client.remove(item)
            reusult = input("Bạn có muốn xóa khách hàng này không (Y:Có/B:Không): ")
            if reusult == "y":
                print("Khách hàng xóa thành công!")
            else:
                break
            break
    else:
        print("Không tìm khách hàng!")

                    

def search_client():
    if not list_client:
        print("Danh sách khách hàng rỗng!")
        return
    input_search = get_validate_input("Nhập vào Mã hoặc khách hàng cần tìm: ")
    find_client = []
    for item in list_client:
        if (input_search.lower() == item.get("id").lower() or input_search.lower() in item.get("name").lower()):
            find_client.append(list_client)
    if not find_client:
        print("Không tìm thấy!")



    
                
                
        




def main():
    while True:
        menu()
        choice = int(input("Nhập vào lựa chọn của bạn: "))
        match choice:
            case 1:
                show_client()
            case 2:
                register_client()
            case 3:
                update_client()
            case 4:
                remove_client()
            case 5:
                search_client
            case 6:
                print()
            case 7:
                print()
            case 8:
                print("Cảm ơn bạn đã sử dụng phần mềm!")
                break
            case _:
                print()


main()
