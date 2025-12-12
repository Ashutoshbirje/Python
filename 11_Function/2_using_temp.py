def swap_with_temp(a, b):
    temp = a
    a = b
    b = temp
    return a, b

num1 = 55
num2 = 66
print("Before swap (with temporary variable):", num1, num2)
num1, num2 = swap_with_temp(num1, num2)
print("After swap (with temporary variable):", num1, num2)
