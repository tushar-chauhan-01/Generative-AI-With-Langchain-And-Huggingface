
def palindrome(s):
    print(s)
    s = s.lower().replace(" ", "")
    print(s[::-1])
    return s == s[::-1]

def factorial(n):
    if n==0:
        return 1
    return n * factorial(n-1)

def count_words(file_path):
    with open(file_path, 'r') as file:
        count = {}
        for line in file:
            for word in line.split():
                word = word.lower().strip(".,!?;:'\"")
                if word:
                    count[word] = count.get(word, 0) + 1
    return count

def validate_email(email):
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def square_numbers(*args):
    return [x**2 for x in args]

square_lambda = lambda *x: [i**2 for i in x]

map_square = list(map(square_lambda, [1, 2, 3, 4, 5]))

map_lambda_square = list(map(lambda x: x**2, [1, 2, 3, 4, 5]))

map_multiple_arg = list(map(lambda x, y: x + y, [1, 2, 3], [4, 5, 6]))

map_upper_string = list(map(lambda x: x.upper(), ["hello", "world", "python"]))

filter_even = list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5]))

map_even = list(map(lambda x:x % 2 == 0, [1, 2, 3, 4, 5]))

if __name__ == "__main__":

    print("palindrome: ", palindrome("Rac e CaR    "))
    print("factorial: ", factorial(5))  # Output: 120
    print("count_words: ", count_words("sample.txt"))
    print("validate_email: ", validate_email("test@example.com"))  # Output: True
    print("validate_email: ", validate_email("invalid-email"))      # Output: False
    print("square_numbers: ", square_numbers(1, 2, 3, 4, 5))  # Output: [1, 4, 9, 16, 25]
    print("square_lambda: ", square_lambda(1,2,3,4,5))  # Output: [1, 4, 9, 16, 25]
    print("map_square: ", map_square)  # Output: [[1], [4], [9], [16], [25]]
    print("map_lambda_square: ", map_lambda_square)  # Output: [1, 4, 9, 16, 25]
    print("map_multiple_arg: ", map_multiple_arg)  # Output: [5, 7, 9]
    print("map_upper_string: ", map_upper_string)  # Output: ['HELLO', 'WORLD', 'PYTHON']
    print("filter_even: ", filter_even)  # Output: [2, 4]
    print("map_even: ", map_even)  # Output: [False, True, False, True, False]