num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

factors1 = []
for i in range(1, num1 + 1):
    if num1 % i == 0:
        factors1.append(i)
print(f"Factors of {num1}: {factors1}")


factors2 = []
for i in range(1, num2 + 1):
    if num2 % i == 0:
        factors2.append(i)
print(f"Factors of {num2}: {factors2}")


common_factors = []
for f in factors1:
    if f in factors2:
        common_factors.append(f)
print(f"Common factors: {common_factors}")


gcd = max(common_factors)
print(f"The Greatest Common Divisor (GCD) is: {gcd}")
