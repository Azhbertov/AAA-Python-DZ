import sys
from datetime import datetime
from functools import wraps


def print_with_time():
    original_write = sys.stdout.write

    def my_write(string_text):
        if string_text == '\n':
            return original_write(string_text)
        time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        string_text_with_time = f'[{time}]: {string_text}'
        return original_write(string_text_with_time)

    sys.stdout.write = my_write
    try:
        print('1, 2, 3')
    finally:
        sys.stdout.write = original_write


def timed_output(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        original_write = sys.stdout.write

        def my_write(string_text):
            if string_text == '\n':
                return original_write(string_text)
            time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            string_text_with_time = f'[{time}]: {string_text}'
            return original_write(string_text_with_time)

        sys.stdout.write = my_write
        try:
            return function(*args, **kwargs)
        finally:
            sys.stdout.write = original_write

    return wrapper


def redirect_output(filepath):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            original_stdout = sys.stdout
            with open(filepath, 'w', encoding='utf-8') as file:
                sys.stdout = file
                try:
                    return function(*args, **kwargs)
                finally:
                    sys.stdout = original_stdout

        return wrapper

    return decorator


@timed_output
def print_greeting(name):
    print(f'Hello, {name}!')


@redirect_output('./function_output.txt')
def calculate():
    for power in range(1, 5):
        for num in range(1, 20):
            print(num ** power, end=' ')
        print()


if __name__ == '__main__':
    print_with_time()
    print_greeting('Nikita')
    calculate()
    with open('function_output.txt', encoding='utf-8') as file:
        print(file.read(), end='')
