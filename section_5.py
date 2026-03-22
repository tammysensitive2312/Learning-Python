from typing import List, AnyStr

# function to read data from file
def read(filename: str) -> List[AnyStr] | None:
    try:
        with open(filename) as f:
            # readlines means to read in multiple lines not to a sequence of character
            # readline -> read in single line
            # read -> read in to a list of sequence character
            return f.readlines()
    except Exception as error:
        print("Something went wrong with: ", error)

# input : Multiple lines of data
# output : A list contains string post processing
def solve(lst_words: List[AnyStr]) -> List[AnyStr] | None:
    i = 0
    result: list[str] = []
    print(len(lst_words))
    while i < len(lst_words):
        line = lst_words[i]
        line = solve1(line)
        result.append(line)
        i += 1
        
    return result
        
# input : single line representing a name
# procedure :
# split string into a list of words, ex : [anna, petrova]
# capitalize the first character of word, ex : [A, n, n, a]
# join two words into a single line, ex: [anna, petrova] -> Anna Petrova
def solve1(line: str) -> str:
    line = line.strip()
    lst_words = line.split()
    lst_words[0] = lst_words[0][0].upper() + lst_words[0][1:]
    lst_words[-1] = lst_words[-1][0].upper() + lst_words[-1][1:]
    line = " ".join(lst_words)
    return line


# def solve1(line: str) -> str:
#     line = line.strip()
#     lst_words = line.split()
#     lst_words[0] = lst_words[0].capitalize()
#     lst_words[-1] = lst_words[-1].capitalize()
#     line = " ".join(lst_words)
#     return line

if __name__ == '__main__':
    data = read('data.txt')
    # print(data)
    print(solve(data))