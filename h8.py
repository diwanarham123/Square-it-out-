start_range = 1
end_range = 10

# Generate squares using list function in python
squares = [number ** 2 for number in range(start_range, end_range + 1)]

#Seperate even and odd squares
even_squares = [square for square in squares if square % 2 == 0]
odd_squares = [square for square in squares if square % 2 != 0]

start_range = 1
end_range = 10

# Generate squares using a list comprehension
squares = [number ** 2 for number in range(start_range, end_range + 1)]

# Separate even and odd squares using list comprehensions
even_squares = [square for square in squares if square % 2 == 0]
odd_squares = [square for square in squares if square % 2 != 0]

print(f"The list of even squares is: {even_squares}")
print(f"The list of odd squares is: {odd_squares}")