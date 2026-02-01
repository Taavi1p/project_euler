#question 4
#largest palindrome made from the product of two 3-digit numbers

#generate list of palindromes, we know that the biggest palindrome under 998001 is 997799.

import math

def find_solution():
    palindrome_list = [997799]
    solution = []

    while solution == []:
        N = palindrome_list[-1]

        number = abs(N)
        third_digit = int(str(number)[2])

        if third_digit != 0:
            palindrome_list.append(N - 1100)
        else:
            palindrome_list.append(N - 110)

        for a in range(100, int(math.sqrt(N)) + 1):
            if N % a == 0:
                b = N // a
                if 100 <= b <= 999:
                    return [N]

find_solution()