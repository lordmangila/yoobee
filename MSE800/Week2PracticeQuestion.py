# Software Bug Tracking System
#
# Requirements
# 1. Ask the user to enter the project name, bug ID, and bug description .
# 2. Ask for the bug severity score (1–5).
# 3. Ask for the estimated hours required to fix the bug.
# 4. Ask for the developer's hourly rate.
# 5. Ask whether the bug is reproducible (yes or no).critical
# 6. Calculate the estimated fixing cost.
# 7. Calculate testing time as 25% of the fixing hours.
# 8. Calculate the total estimated development time and cost, including testing.
# 9. Use comparison operators to determine whether:
#    o The bug is critical (severity ≥ 4).
#    o Fixing the bug requires more than 8 hours.
#    o Total estimated cost exceeds $1,000.
#    o The bug requires urgent attention (critical and reproducible).
# 10. Display a formatted bug report using f-strings.
#
# Note: The developer is responsible for both fixing the bug and testing it.
#       Therefore, the developer's hourly rate is used to calculate both fixing and testing costs.
#       Testing time is estimated as 25% of the fixing time.

projectName = input("Enter the project name: ")
bugID = input("Enter the bug ID: ")
bugDescription = input("Enter the bug description: ")
bugSeverityScore = int(input("Enter the bug severity score (1-5): "))
estimatedFixingHours = float(input("Enter the estimated hours required to fix the bug: "))
developerHourlyRate = float(input("Enter the developer's hourly rate: "))
reproducible = input("Is the bug reproducible (yes or no): ")

# Calculate estimated fixing cost
estimatedFixingCost = estimatedFixingHours * developerHourlyRate

# Calculate testing time as 25% of the fixing hours
testingTime = estimatedFixingHours * 0.25

# Calculate the total estimated development time and cost, including testing
estimatedDevelopmentTime = estimatedFixingHours + testingTime
estimatedDevelopmentCost = estimatedDevelopmentTime * developerHourlyRate

# Use comparison operators to determine whether:
isReproducible = reproducible.lower() == "yes"
isCritical = bugSeverityScore >= 4
requiresMoreThan8Hours = estimatedFixingHours > 8
totalCostExceeds1000 = estimatedDevelopmentCost > 1000
requiresUrgentAttention = isCritical and isReproducible

# Output the bug report using f-strings
print(f"""
===========
Bug Report:
===========

Project Name: {projectName}
Bug ID: {bugID}
Bug Description: {bugDescription}
Bug Severity Score: {bugSeverityScore}
Estimated Fixing Hours: {estimatedFixingHours}
Developer's Hourly Rate: {developerHourlyRate}
Reproducible: {reproducible}

Estimated Fixing Cost: {estimatedFixingCost: .2f}
Testing Time: {testingTime}
Total Estimated Development Time: {estimatedDevelopmentTime}
Total Estimated Development Cost: {estimatedDevelopmentCost: .2f}

Is Reproducible: {isReproducible}
Is Critical: {isCritical}
Requires More Than 8 Hours: {requiresMoreThan8Hours}
Total Cost Exceeds $1,000: {totalCostExceeds1000}
Requires Urgent Attention: {requiresUrgentAttention}
""")
