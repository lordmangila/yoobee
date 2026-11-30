# Grade Classifier
#
# @since     November 29, 2026
# @author    Lord Mangila
# @copyright 2026 Copyright (c) Lord Mangila
#
# Objective: Create a program that takes students' scores as input and assigns a grade
#            based on the score. The grades should be A, B, C, D, or F.
#
# Requirements:
# • Ask for user input(format: [score1,score2,score3,…])
# • Utilize a list to store scores and their corresponding grades.
# • Iterate over the list of scores using a loop.
# • Use comparison operators within conditional statements to determine the appropriate grade for each score.
# • Print each student's score (keep 1 place after point) along with their respective grade.
#   A: 90 and above
#   B: 80 to 89
#   C: 70 to 79
#   D: 60 to 69
#   F: below 60

class GradeClassifier:
    def __init__(self, scores: str) -> None:
        self.scores = self.convert_input_to_list(scores)

    # convert input string to list of scores
    def convert_input_to_list(self, scores: str) -> list:
        # strip extra spaces and split commas
        return scores.strip().split(',')

    # determine grade based on score
    def determine_grade(self, score: float) -> str:
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"

    # execute the grade classification process
    def execute(self) -> None:
        # iterate over the list of scores
        for score in self.scores:
            score = float(score)
            grade = self.determine_grade(score)

            print(f"{score:.1f} {grade}")
            

#################
# Main program
#
# Sample Input: 90,89,80,79,70,69,60,59.9
# Expected Output:
#   90.0 A
#   80.0 B
#   70.0 C
#   60.0 D
#   5.8 F
#################

scores = input("Enter student scores (comma-separated): ")

grade_classifier = GradeClassifier(scores)
grade_classifier.execute()
