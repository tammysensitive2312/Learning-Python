# def display(name, age, address):
#     print("My information:")
#     print("Name", name)
#     print("Age", age)
#     print("Address", address)

def display(name, age, address):
    print(f"Name: {name}, Age: {age}, Address: {address}")

def display(list):
    print("Size of list:", len(list))
    count = 0
    for i in range(0, len(list)):
        count += 1
        print(count)


if __name__ == '__main__':
    list = [1, 2, 3, 4, 5]
    display(list)
