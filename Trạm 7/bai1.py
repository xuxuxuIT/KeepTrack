def bmi(weight, height, ndigits=1):
    return round(weight/ height **2, ndigits)

print(bmi(60, 1.7))
print(bmi(height=1.7, weight=60))
print(bmi(60, 1.7, ndigits=2))