# Create a list of square values between a user-specified range and separate odd and even values

# Taking user input from user for range
start = int(input("Enter the starting number of the range: "))
end = int(input("Enter the ending number of the range: "))

# Create list of squares
squares = [i**2 for i in range(start, end+1)]
print("List of squares:", squares)

# Separate odd and even squares
even_squares = [x for x in squares if x % 2 == 0]
odd_squares = [x for x in squares if x % 2 != 0]

print("Even squares:", even_squares)
print("Odd squares:", odd_squares)
