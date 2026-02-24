BOLD = '\033[1m'
UNDERLINE = '\033[4m'
END = '\033[0m'

print (BOLD + UNDERLINE + "Enter 5 Numbers" + END)
numbers = [int(input("number 1:")), int(input("number 2:")), int(input("number 3:")), int(input("number 4:")), int(input("number 5:"))]
numbers.sort()
result = sum(numbers)
print(numbers)
print(result)
