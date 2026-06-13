start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

# Create list of square values
square_list = []

for i in range(start, end + 1):
    square_list.append(i * i)

print("List of square values:", square_list)

# Separate even and odd square values
even_list = []
odd_list = []

for num in square_list:
    if num % 2 == 0:
        even_list.append(num)
    else:
        odd_list.append(num)

print("Even square values:", even_list)
print("Odd square values:", odd_list)