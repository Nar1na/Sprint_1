def digit_root(num):
    while True:
        if num <= 9:
            return num
        num_as_str = str(num)
        num = 0
        for digit in num_as_str:
            num += int(digit)

print(digit_root(4851))
print(digit_root(97569))
print(digit_root(889987))
print(digit_root(123))
