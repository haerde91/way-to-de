# ==================================================
# CONDITIONS
# ==================================================

# --------------------------------------------------
# 1. Basic concept
# --------------------------------------------------

# if allows the program to execute code
# when a condition is True.


# --------------------------------------------------
# 2. Basic examples
# --------------------------------------------------

age = 20

if age >= 18:
    print("You are an adult")


# Multiple instructions inside if

age = 20

if age >= 18:
    print("You are an adult")
    print("You can vote")


# Code outside if

age = 15

if age >= 18:
    print("You are an adult") # wciecie determinuje przynaleznosc do bloku if

print("Program finished")

##################################################
# --------------------------------------------------
# 3. else
# --------------------------------------------------
age = 15

if age >= 18:
    print("You are an adult")
else:
    print("You are not an adult")

##################################################
# --------------------------------------------------
# 4. elif
# --------------------------------------------------

age = 15

if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")

# --------------------------------------------------
# 5. Important notes
# --------------------------------------------------

# if checks the first condition.
#
# elif checks another condition
# if the previous condition was False.
#
# else executes when all previous conditions
# were False.
#
# Python executes only the first block
# whose condition is True.
#
# Indentation determines which instructions
# belong to a block.
#################################################

#exercise#

temperature = 31
if temperature > 30:
    print("Hot")
elif temperature > 15:
    print("Warm")
else:
    print("Cold")