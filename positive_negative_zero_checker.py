# ========================================
# Number Sign Checker
# ========================================
# This program identifies whether a given
# number is positive, negative, or zero.
# The result is displayed after evaluation.
# ========================================

# Ask the user to enter a number
num = float(input("Enter a number: "))

# Determine the sign of the number
if num > 0:
    print("Result: The number is POSITIVE.")
elif num < 0:
    print("Result: The number is NEGATIVE.")
else:
    print("Result: The number is ZERO.")
