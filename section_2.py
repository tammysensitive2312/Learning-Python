name = 'truong'
age = 23
address = 'Hanoi'
single = True

# dict luôn có key là duy nhất, value không là duy nhất

### Create
TRUONG = {
    'name': 'truong',
    'age': 23,
    'number': 23,
    'address': 'Hanoi',
    'single': 'yes'
}
#
# xe_tai_01 = {
#     'license_plate': '29A0000',
#     'capacity': 5000,
#     'enable': True,
# }
#
# ### CRUD - Create,Read, Update, Delete
# ### Read
#
# # Ex 1:
# print(xe_tai_01['license_plate'])
# # print(xe_tai_01['name'])
#
# # Ex 2:
# print(xe_tai_01.get('name'))
#
# ### Update
# xe_tai_01['license_plate'] = '18A00001'
# print(xe_tai_01['license_plate'])
#
# ### delete
# del xe_tai_01['license_plate']
# print(xe_tai_01)
# # print(xe_tai_01['license_plate'])
#
# # method pop() - hàm này sẽ xoá và trả về kết quả vừa xoá
# capacity = xe_tai_01.pop('capacity')
# print(capacity)
# print(xe_tai_01)

for key in TRUONG:
    print(key, TRUONG[key])

print("------------------------------------------------------")

for key in TRUONG.keys():
    print(key)

print("------------------------------------------------------")

for value in TRUONG.values():
    print(value)

print("------------------------------------------------------")

for value in TRUONG.items():
    print(value)

print("------------------------------------------------------")

''' Mini project
Viết một chương trình nhỏ quản lý quãng đường của một xe giao hàng.
1. Khởi tạo một mảng (list) chưá các 

'''