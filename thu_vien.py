lib = {}

n = int(input("Nhập số sách: "))
for i in range(n):
    print("\nNhập thông tin sách thứ ", i+1)
    ma = input("Nhập mã sách: ")
    nam = int(input("Nhập năm xuất bản: "))
    gia = int(input("Nhập vào giá sách: "))

    thong_tin_co_dinh = (ma, nam, gia)

    m = int(input("Nhập số người mượn: "))
    name = []
    for j in range(m):
        ten = input("Nhập tên người mượn: ")
        name.append(ten)

    k = int(input("Nhập số lượng tag: "))
    tag = set()
    for g in range(k):
        the_loai = input("Nhập thể loại: ")
        tag.add(the_loai)

    lib[ma] = {"Thông tin cố định": thong_tin_co_dinh, "Danh sách người đã mượn sách" : name, "Thể loại": tag}

print(lib)

print("\n=====QUẢN LÝ THƯ VIỆN=====")
for ma, thongtin in lib.items():
    print("Mã : ", ma)
    print("Thông tin cố định: ", thongtin["Thông tin cố định"])
    print("Những người đã mượn sách:a ", thongtin["Danh sách người đã mượn sách"])
    print("Thể loại: ", thongtin["Thể loại"])

max_ma = ""
max_muon = 0
for ma, thongtin in lib.items():
    muon = len(thongtin["Danh sách người đã mượn sách"])
    if max_muon < muon:
        max_ma = ma
        max_muon = muon

print("Mã sách có người mượn nhiều nhất là: ", max_ma)
print("Số người mượn là: ", max_muon)
