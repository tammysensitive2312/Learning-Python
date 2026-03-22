import json
import sys
from typing import Dict

# exception handling
# read file
# write

def save(data: Dict) -> None:
    try:
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
            print("Saved successfully")
    except Exception as e:
        print(e)


def read_from_file() -> None:
    try:
        # 'r' standing for 'read'
        with open("data_lophoc.json", 'r', encoding='utf-8') as file:
            data = json.load(file)
            print("Load successful")
            print(data)
    except FileNotFoundError:
        print("Incorrect file path")
    except json.JSONDecodeError:
        print("Incorrect file format, not in json format")
    except Exception as e:
        print("Exception occurred:", e)


def save_data_to_file(data: Dict) -> None:
    # override write ( lost old data )
    with open("data.txt", 'w', encoding='utf-8') as file:
        file.write(str(data))

    # append (write in to last line)
    # with open("data.txt", 'a', encoding='utf-8') as file:
    #     file.write(str(data))

    # with open("data.txt", 'x', encoding='utf-8') as file:
    #     file.write(str(data))

def add (a: int, b: int) -> int:
    try:
        return a + b
    except Exception:
        print("Something went wrong")

if __name__ == '__main__':

    data = read_from_file()
    print(data)