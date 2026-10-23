string = input("Enter a string: ")

n = len(string)

reversed_string = ""

for char in string :
    reversed_string = char + reversed_string 

print(reversed_string)

# reversed_string = string[::-1]
# print("Reversed string:", reversed_string)