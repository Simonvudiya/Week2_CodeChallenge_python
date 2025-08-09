#1. Large Power
def large_power(base, exponent):
    if base ** exponent > 5000:
        return True
    else:
        return False
print(large_power(5,5))

#2.Divisible By Ten
def divisible_by_10(num):
    if num % 10 == 0:
        return True
    else:
        return False
