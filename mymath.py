

# Mathematical Functions Module

def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."

    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result


def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def reverse_number(n):
    if n < 0:
        return -int(str(abs(n))[::-1])

    return int(str(n)[::-1])