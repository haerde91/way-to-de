# ==================================================
# LISTS
# ==================================================

# --------------------------------------------------
# 1. Basic concept
# --------------------------------------------------

# A list is a collection of values
# stored in a specific order.


# --------------------------------------------------
# 2. Creating a list
# --------------------------------------------------

ages = [29, 34, 41, 25]

print(ages)
print(type(ages))


# --------------------------------------------------
# 3. Indexing
# --------------------------------------------------

# Lists use indexes starting from 0.
#
# index:   0   1   2   3
# value:  29  34  41  25

print(ages[0])
print(ages[2])
print(ages[3])


# Negative indexes start from the end.
#
# index:  -4  -3  -2  -1
# value:  29  34  41  25

print(ages[-1])
print(ages[-2])
print(ages[-4])


# --------------------------------------------------
# 4. Changing list elements
# --------------------------------------------------

ages[2] = 50

print(ages)

ages[-1] = 100

print(ages)


# --------------------------------------------------
# 5. Length of a list
# --------------------------------------------------

print(len(ages))
print(ages[len(ages) - 1])


# --------------------------------------------------
# 6. Adding elements
# --------------------------------------------------

# append() adds an element to the end of a list.

ages.append(60)

print(ages)


# insert() adds an element at a specific index.

ages.insert(1, 100)

print(ages)


# --------------------------------------------------
# 7. Removing elements
# --------------------------------------------------

# remove() removes the first matching value.

ages.remove(100)

print(ages)


# pop() removes an element using its index
# and returns the removed value.

removed_age = ages.pop(2)

print(ages)
print(removed_age)


# --------------------------------------------------
# 8. Checking elements
# --------------------------------------------------

# in checks whether a value exists in a list.

print(34 in ages)
print(99 in ages)

# not in checks whether a value does not exist.

print(99 not in ages)
print(34 not in ages)


# --------------------------------------------------
# 9. Counting elements
# --------------------------------------------------

# count() returns how many times
# a value occurs in a list.

data = [29, None, 41, None, 25]

print(data.count(None))


# --------------------------------------------------
# 10. Sum of elements
# --------------------------------------------------

# sum() adds numeric values from a list.

ages = [29, 34, 41, 25]

print(sum(ages))


# --------------------------------------------------
# 11. Important notes
# --------------------------------------------------

# Lists are ordered collections of values.
#
# Indexes start from 0.
#
# Negative indexes start from the end.
#
# List elements can be changed using their indexes.
#
# len() returns the number of elements in a list.
#
# append() adds an element to the end.
#
# insert() adds an element at a specific index.
#
# remove() removes the first matching value.
#
# pop() removes an element using its index
# and returns the removed value.
#
# in checks whether a value exists in a list.
#
# not in checks whether a value does not exist.
#
# count() returns how many times
# a value occurs in a list.
#
# sum() returns the sum of numeric values.
