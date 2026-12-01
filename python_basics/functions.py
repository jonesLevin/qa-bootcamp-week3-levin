
def bmi_calculator(height: float, weight: float) -> float:
    return (height / (weight ** 2));


bmi_1 = bmi_calculator(181.4, 67.9)

print(f'BMI = ', {bmi_1})