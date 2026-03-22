from typing import Dict

lop_hoc = {}

n = int(input("Nhập vào số sinh viên: "))

def save_data_to_file(data: Dict) -> None:
    # override write ( lost old data )
    try:
        with open("data.txt", 'w', encoding='utf-8') as file:
            file.write(str(data))
            print("Save data successfully!")
    except Exception as e:
        print(e)

for i in range(n):
    print(f'\nNhập vào thông tin của sinh viên thứ {i + 1}:\n')
    msv = input("Nhập vào mã sinh viên: ")
    nam_sinh = int(input("Nhập vào năm sinh: "))
    nganh_hoc = input("Nhập vào ngành học: ")

    thong_tin_co_dinh = (msv, nam_sinh, nganh_hoc)

    m = int(input("Nhập vào số môn học đã đăng ký: "))
    mon_hoc = []
    for j in range(m):
        mon = input(f'Nhập môn học thu {j+1}: ')
        mon_hoc.append(mon)
    
    a = int(input("Nhập vào số clb đã tham gia: "))
    clb = set()
    for k in range(a):
        clb_tg = input("Nhập vào clb đã tham gia: ")
        clb.add(clb_tg)
    
    lop_hoc[msv] = {"Thông tin cố định" : thong_tin_co_dinh, "Môn học": mon_hoc, "Câu lạc bộ": clb}

print("\n=====Danh sách sinh viên=====")

for ma, thong_tin in lop_hoc.items():
    print("Ma: ", ma)
    print("Thông tin cố định: ", thong_tin["Thông tin cố định"])
    print("Môn học: ", thong_tin["Môn học"])
    print("Câu lạc bộ: ", thong_tin["Câu lạc bộ"])

max_clb = 0
sv_max = ""
for ma, thong_tin in lop_hoc.items():
    so_clb = len(thong_tin["Câu lạc bộ"])
    if so_clb > max_clb:
        max_clb = so_clb
        sv_max = ma

print("\nSinh viên tham gia nhiều CLB nhất:")
print("Mã sinh viên:", sv_max)
print("Số CLB:", max_clb)

variable = str(lop_hoc)

save_data_to_file(lop_hoc)
