def pattern(n):
    for i in range(1, n + 1):
        result = ""

        for j in range(1, i + 1):
            result = result + str(j) + " "

        print(result)
#pattern(5)


def dummy(n):
    word=""
    for i in range(n):
        word += str(i + 1) + ' '
        print(word)


dummy(5)