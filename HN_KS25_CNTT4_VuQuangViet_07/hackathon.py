transactions = [{
    'id': 'TX001',
    'content': 'Thu tien ban hang thang 5',
    'type': "Thu",
    'extra_fee': 25000000,
    'rate': 10,
    'total_amount': 27500000,
    'class': 'Lớn'
}]

# nhiệm vụ 1
def show_transactions(transactions_list):
    if not transactions_list:
        print("Hệ thống hiện chưa ghi nhận giao dịch nào!")
        return
    
    print("--- DANH SÁcH GIAO DỊCH HIỆN TẠI ---")
    print(f"{'Mã giao dịch':<6} | {'Nội dung/Lý do thu chi':<25} | {'Loại giao dịch'} | {'Số tiền phát sinh (VND)':<10} | {'Thuế áp dụng (%)'} | {'Số tiền thực tế (Sau thuế)':<10} | Phân loại hạng quy mô")
    print("-"*159)
    for transaction in transactions_list:
        print(f"{transaction['id']:<12} | {transaction['content']:<25} | {transaction['type']:<14} | {transaction['extra_fee']:<23,} | {f'{transaction['rate']} %':<16} | {transaction['total_amount']:<26,} | {transaction['class']}")

def find_transaction_by_id(transactions_list, id):
    for transaction in transactions_list:
        if transaction['id'] == id:
            return transaction     
    return None

def validate_info():
    while True:
        content = input("Nhập nội dung/lý do thu chi: ").strip().capitalize()
        
        if content == "":
            print("Không được để trống")
            continue
        break

    while True:
        trans_type = input("Nhập loại giao dịch: ").strip().capitalize()
        
        if trans_type == "":
            print("Không được để trống")
            continue

        if trans_type not in ("Thu", "Chi"):
            print("Loại giao dịch bắt buộc phải là 'Thu' hoặc 'Chi")
            continue
        break

    while True:
        try:
            extra_fee = int(input("Nhập tiền phát sinh: ").strip())
            
            if extra_fee <= 0:
                print("Số tiền phát sinh phải là số nguyên lớn hơn 0")
                continue
            break
        except:
            print("Số tiền phát sinh phải là số nguyên lớn hơn 0")

    while True:
        try:
            rate = int(input("Nhập thuế suất (%): ").strip())
            
            if rate < 0:
                print("Thuế xuất phải là số nguyên lớn hơn 0")
                continue
            break
        except:
            print("Thuế xuất phải là số nguyên lớn hơn 0")
    
    return content, trans_type, extra_fee, rate

# Nhiệm vụ 7
def classify_class(total_amount):
    if total_amount < 2000000:
        return 'Nhỏ'
    elif total_amount < 10000000:
        return 'Vừa'
    elif total_amount < 50000000:
        return 'Lớn'
    else: return 'Rất lớn'

# Nhiệm vụ 2
def create_transaction(transactions_list):
    while True:
        new_id = input("Nhập mã giao dịch mới: ").strip().upper()
        
        if new_id == "":
            print("Không được để trống")
            continue
        
        if find_transaction_by_id(transactions_list, new_id):
            print("Mã giao dịch đã tồn tại, vui lòng nhập mã mới")
            continue
        break

    content, trans_type, extra_fee, rate = validate_info()

    total_amount = 0
    total_amount += extra_fee * (1 + rate/100)

    transactions_list.append({
        'id': new_id,
        'content': content,
        'type': trans_type,
        'extra_fee': extra_fee,
        'rate': rate,
        'total_amount': int(total_amount),
        'class': classify_class(total_amount)
    })

    print(f"Đã ghi nhận giao dịch mã {new_id} thành công")

# nhiệm vụ 3
def update_transaction(transactions_list):
    if not transactions_list:
        print("Hệ thống hiện chưa ghi nhận giao dịch nào!")
        return
    
    while True:
        update_id = input("Nhập mã giao dịch cần cập nhật: ").strip().upper()
        
        if update_id == "":
            print("Không được để trống")
            continue
        break

    found = find_transaction_by_id(transactions_list, update_id)
    if found:
        new_content, new_trans_type, new_extra_fee, new_rate = validate_info()

        found['content'] = new_content
        found['type'] = new_trans_type
        found['extra_fee'] = new_extra_fee
        found['rate'] = new_rate

        new_total_amount = 0
        new_total_amount += new_extra_fee * (1 + new_rate/100)
        found['total_amount'] = int(new_total_amount)
        found['class'] = classify_class(new_total_amount)

        print(f"Cập nhật thành công giao dịch mã {update_id}")
    else:
        print(f"Không tìm thấy giao dịch mã {update_id}")

# nhiệm vụ 4
def delete_transaction(transactions_list):
    if not transactions_list:
        print("Hệ thống hiện chưa ghi nhận giao dịch nào!")
        return
    
    while True:
        delete_id = input("Nhập mã giao dịch cần cập nhật: ").strip().upper()
        
        if delete_id == "":
            print("Không được để trống")
            continue
        break

    found = find_transaction_by_id(transactions_list, delete_id)
    if found:
        while True:
            is_comfirmed = input("Bạn có chắc muốn xóa giao dịch tài chính này không? (Y/N): ").strip().upper()

            if is_comfirmed == 'Y':
                transactions_list.remove(found)
                print(f"Đã xóa thành công giao dịch mã {delete_id}")
                break
            elif is_comfirmed == 'N':
                print("Đã hủy thao tác")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập 'Y' hoặc 'N'")
    else:
        print(f"Không tìm thấy giao dịch mã {delete_id}")

# nhiệm vụ 5
def search_transaction(transactions_list):
    if not transactions_list:
        print("Hệ thống hiện chưa ghi nhận giao dịch nào!")
        return
    
    while True:
        keyword = input("Nhập mã giao dịch cần cập nhật: ").strip()
        
        if keyword == "":
            print("Không được để trống")
            continue
        break
    
    valid = False
    print("--- DANH SÁcH GIAO DỊCH HIỆN TẠI ---")
    print(f"{'Mã giao dịch':<6} | {'Nội dung/Lý do thu chi':<25} | {'Loại giao dịch'} | {'Số tiền phát sinh (VND)':<10} | {'Thuế áp dụng (%)'} | {'Số tiền thực tế (Sau thuế)':<10} | Phân loại hạng quy mô")
    print("-"*159)
    for transaction in transactions_list:
        if transaction['id'] == keyword.upper() or keyword.lower() in transaction['content'].lower():
            print(f"{transaction['id']:<12} | {transaction['content']:<25} | {transaction['type']:<14} | {transaction['extra_fee']:<23,} | {f'{transaction['rate']} %':<16} | {transaction['total_amount']:<26,} | {transaction['class']}")
            valid = True

    if not valid:
        print(f"Không tìm thấy giao dịch trùng với từ khóa {keyword}")

# nhiệm vụ 6
def class_count(transactions_list):
    very_large = 0
    large = 0
    mid = 0
    small = 0

    for transaction in transactions_list:
        if transaction['class'] == 'Rất lớn':
            very_large += 1
        elif transaction['class'] == 'Lớn':
            large += 1
        elif transaction['class'] == 'Vừa':
            mid += 1
        else:
            small +=1

    print(f"Số lượng giao dịch thuộc nhóm 'Rất lớn' có {very_large} giao dịch")
    print(f"Số lượng giao dịch thuộc nhóm 'Lớn' có {large} giao dịch")
    print(f"Số lượng giao dịch thuộc nhóm 'Vừa' có {mid} giao dịch")
    print(f"Số lượng giao dịch thuộc nhóm 'Nhỏ' có {small} giao dịch")

def main():
    while True:
        choice = input('''
1. Hiển thị nhật ký giao dịch
2. Ghi nhận giao dịch mới
3. Cập nhật chứng từ giao dịch
4. Xóa giao dịch lỗi
5. Tìm kiếm giao dịch
6. Thống kê tổng dòng tiền
7. Thoát chương trình
Nhập lựa chọn (1-7): ''').strip()
        
        match choice:
            case "1":
                show_transactions(transactions)

            case "2":
                create_transaction(transactions)

            case "3":
                update_transaction(transactions)

            case "4":
                delete_transaction(transactions)

            case "5":
                search_transaction(transactions)

            case "6":
                class_count(transactions)

            # nhiệm vụ 8
            case "7":
                print("Cảm ơn đã sử dụng hệ thống, see u soon!")
                break
            case _:
                print("Lựa chọn không hợp lê, vui lòng nhập 1-7")
main()