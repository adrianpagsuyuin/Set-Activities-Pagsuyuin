print("\nActivity 1: Remove Duplicates")
numbers = [1, 2, 2, 3, 4, 4, 5]

# Convert to set to get unique values
unique_numbers = set(numbers)

print(unique_numbers) 


print("\nActivity 2: Add and Remove")
fruits = {"apple", "banana"}

#Add "orange"
fruits.add("orange")

#Remove "banana"
fruits.remove("banana")

print(fruits)


print("\nActivity 3: Set Operations")
A = {1, 2, 3}
B = {3, 4, 5}

# Union (All items)
print("Union:", A | B)

# Intersection (Common items)
print("Intersection:", A & B)

print("\nActivity 4 (Challenge): Common Students")
classA = {"Era", "Ruzzel", "Adrian"}
classB = {"Ruzzel", "Adrian", "Lyka"}

# Find students in BOTH classes (Intersection)
both = classA & classB
print("Students in both:", both)

# Find ALL students (Union)
all_students = classA | classB
print("All unique students:", all_students)


