import math, sys
sys.set_int_max_str_digits(10**6)
print(str(math.factorial(int(input()))).replace('0', '')[-1])