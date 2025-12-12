def swap_without_temp(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b
num1 = 55
num2 = 66
print("Before swap (without temporary variable):", num1, num2)
num1, num2 = swap_without_temp(num1, num2)
print("After swap (without temporary variable):", num1, num2)
