def bmi(weight, height):
    res = ""
    bmi = weight / (height * height)
    if bmi <= 18.5:
        res = "Underweight"
    elif bmi <= 25.0:
        res = "Normal"
    elif bmi <= 30.0:
        res = "Overweight"
    else:
        res = "Obese"
    return res
