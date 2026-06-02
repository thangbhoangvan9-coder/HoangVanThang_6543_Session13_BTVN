while True:
    choice = input('''
QUẢN LÝ NHÂN SỰ - STAFF MANAGER
                   
1. Thêm nhân viên mới 
2. Danh sách nhân viên 
3. Tìm kiêm nhân viên (Theo mã)
4. xoá nhân viên khỏi hệ thống 
5. thoát trương chình
''')
    
    match choice:
        case '1':
            Dictionary = ['id','name', 'salary']
            name = input('Nhập tên nhân viên')
            if name == "":
                print("Tên nhân viên không được để trống")
                continue
            salary = float(input('mức lương nhân viên'))
            if salary < 0:
                print("Mức lương phải là số dương")
                break
            else:
                print('Đã thêm nhân viên thành công')
        case '2':
            if len(Dictionary) == 0:
                print("Chưa có dữ liệu nhân sự!")
            else: 
                print('Danh sách sổ tiết kiệm')
                for i in range(len(Dictionary)):
                    accont = Dictionary[i]
                print(
                f'{i + 100}. Mã số: {accont['id']}'
                f'Ten nhan vien: {accont['name']}'
                f'Mức lương nhân viên: {accont['salary']}')
        

            
            
        case '5':
            print('thoát trương chình')
            break