import random  # Import the 'random' module which allows generating random numbers

v = []  # Create an empty list called 'v' that will store 20 random numbers

# Generate 20 random numbers between 1 and 100, and add them to the list 'v'
for i in range(20):
    v.append(random.randint(1, 100))  # 'random.randint(1, 100)' generates a random integer between 1 and 100

# Print the original vector with the 20 generated numbers
print("Original vector \n", v)

even_vec = []   # Empty list to store even numbers from vector 'v'
odd_vec = []    # Empty list to store odd numbers from vector 'v'

# Traverse the 20 elements of vector 'v'
for i in range(20):
    if v[i] % 2 == 0:  # Check if the number at position 'i' is even
        even_vec.append(v[i])  # If even, add it to the list 'even_vec'
    else:
        odd_vec.append(v[i])   # If odd, add it to the list 'odd_vec'

# Print the even numbers found
print("Even vector\n", even_vec)

# Print the odd numbers found
print("Odd vector\n", odd_vec)
