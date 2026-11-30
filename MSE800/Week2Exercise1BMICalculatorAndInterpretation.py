# BMI Calculator and Interpretation
#
# @since     November 29, 2026
# @author    Lord Mangila
# @copyright 2026 Copyright (c) Lord Mangila
#
# Requirements:
# • Build a BMI (Body Mass Index) calculator that computes the BMI score based on
#   a person's weight and height.
# • Use conditional statements to interpret the BMI score into categories such as
#   Underweight, Normal weight, Overweight, and Obese.
# • Set the BMI classification thresholds as follows:
#   - Underweight: less than 18.5
#   - Normal weight: 18.5 to 24.9
#   - Overweight: 25 to 29.9
#   - Obese: 30 or more
# • Print out the person's BMI score and interpretation.

class BMICalculator:
    def __init__(self, weight: float, height: float) -> None:
        self.weight = weight
        self.height = height
        self.score = 0.0
        self.interpretation = ""

    # calculate BMI score
    def calculate(self) -> float:
        # convert height to meters
        height_m = self.height / 100

        # round off weight to two decimal places
        return round(self.weight / (height_m ** 2), 1)

    # interpret BMI score: Underweight, Normal weight, Overweight, and Obese
    def interpret(self) -> str:
        if self.score < 18.5:
            return "Underweight"
        elif 18.5 <= self.score <= 24.9:
            return "Normal weight"
        elif 25 <= self.score <= 29.9:
            return "Overweight"
        else:
            return "Obese"

    # display BMI score and interpretation
    def display(self) -> None:
        template = f"""
Weight: {self.weight:.1f} kg
Height: {self.height:.1f} cm

BMI: {self.score:.1f}
Interpretation: {self.interpretation}
"""
        print(template)

    def execute(self) -> None:
        self.score = self.calculate()
        self.interpretation = self.interpret()
        self.display()

#################
# Main program
#
# Sample Input and Output Tests:
# • 72, 155 -> 30, Obese
# • 71.8, 155 -> 29.9, Overweight
# • 60.1, 155 -> 25, Overweight
# • 59.8, 155 -> 24.9, Normal weight
# • 44.4, 155 -> 18.5, Normal weight
# • 44.3, 155 -> 18.4, Underweight
#################

weight = float(input("Enter weight (kilograms): "))
height = float(input("Enter height (centimeters): "))

calculator = BMICalculator(weight, height)
calculator.execute()
