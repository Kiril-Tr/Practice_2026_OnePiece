str_a = "50"
str_b = "2.5"
number = 10

real_int = int(str_a)
real_float = float(str_b)

sum_result = real_int + number
mult_result = real_float * 4

print("Original Text:", str_a)
print(f"Sum (50 + 10): {sum_result}")
print(f"Multiplication (2.5 * 4): {mult_result}")

final_msg = f"My Final Result is {sum_result}"
print(final_msg)