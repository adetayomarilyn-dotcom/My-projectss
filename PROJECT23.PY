user_input = input("Enter numbers separated by spaces: ")

numbers = [int(x) for x in user_input.split()]

odd_numbers = [num for num in numbers if num % 2 != 0]
even_numbers = [num for num in numbers if num % 2 == 0]

print("Original List:", numbers)
print("Odd Numbers List:", odd_numbers)
print("Even Numbers List:", even_numbers)
