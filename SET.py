#PART 1
class color:
    RED = '\033[91m'
    YELLOW = '\033[93m'
    GREEN = '\033[92m'
    BROWN = '\033[36m'
    BRIGHT_RED = '\033[1;31m'


BOLD = '\033[1m'
UNDERLINE = '\033[4m'
END = '\033[0m'

number = {1,2,3,4,5}
extendnumber = {1,2,3,4,5}
extendnumber.add(6)
print("")
print(BOLD + UNDERLINE + 'I' + END)
print(BOLD + color.RED + "Original Set:" + END, number)
print(BOLD + color.YELLOW + "After Adding 6:" + END, extendnumber)

#PART 2
fruits = {'apple', 'banana', 'mango', 'orange'}
fruits.remove('banana')
fruits.add('grape')
print("")
print(BOLD + UNDERLINE + 'II' + END)
print(BOLD + color.YELLOW + 'Updated Set:' + END, fruits)

#PART 3
set1 = {1,2,3,4}
set2 = {3,4,5,6}
set3 = set1.union(set2)
set4 = set1.intersection(set2)
print("")
print(BOLD + UNDERLINE + 'III' + END)
print(BOLD + color.GREEN + 'Union:' + END, set3)
print(BOLD + color.BROWN + 'Intersection:' + END, set4)

#PART4
A = {'red', 'green', 'blue'}
B = {'yellow', 'green', 'orange'}
print("")
print(BOLD + UNDERLINE + 'IV' + END)
print("\033[1;31m'The difference between A and B is " + END, A - B)

#PART5
animals = {'Armadillo', 'Sphynx', 'Pigeon', 'Orca'}

print("")
print(BOLD + UNDERLINE + 'V' + END)
while True:
    useranimal = input("Enter an Animal Name:")

    if useranimal in (animals):
        print(useranimal, 'is in the set.')
        print(color.GREEN + 'Animals in the set:' + END)
        print('Armadillo')
        print('Sphynx')
        print('Pigeon')
        print('Orca')
    else:
        print(color.RED + useranimal, 'is not in the set, try again.' + END)
        print(color.YELLOW + 'Animals in the set:' + END)
        print('Armadillo')
        print('Sphynx')
        print('Pigeon')
        print('Orca')



