class color:
    GREEN = '\033[92m'
    RED = '\033[91m'
    PURPLE = '\033[95m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'



RESET = '\033[0m'
BOLD = '\033[1m'

# # PROBLEM 1:
#
# print(color.GREEN + "Positive" + RESET, "or", color.RED + "Negative" + RESET)
# number = input(color.YELLOW + "Please enter a number:" + RESET)
#
#
# try:
#     integer = int(number)
#     number1 = str(integer)
#     if integer > 0:
#         print( color.BLUE + number1 + RESET, "is", color.GREEN + "Positive" + RESET)
#
#     else:
#         print(color.BLUE + number1 + RESET, "is", color.RED + "Negative" + RESET)
#
# except ValueError:
#     if isinstance(number, str):
#         print(color.PURPLE + "Nope, this is not an integer >O<" + RESET)
#
#     else:
#         pass

# PROBLEM 2
# print(color.BLUE + "Odd" + RESET, "or", color.YELLOW + "Even" + RESET)
# number = input(color.PURPLE + "Please enter a number:" + RESET)
#
# try:
#     integer = int(number)
#     if integer % 2 == 0:
#         print("This is", color.YELLOW + "EVEN" + RESET)
#     else:
#         integer % 2 == 1
#         print("This is", color.BLUE + "ODD" + RESET)
# except ValueError:
#     if isinstance (number, str):
#         print(color.CYAN + "uhm... idk ._.'" + RESET)
#
# PROBLEM 3

# print("Para sa Bayan, Boto ng Sanlibutan")
# print(color.GREEN + "Check if you are eligible to vote" + RESET)
# number = input(color.BLUE + "Enter Your Age: " + RESET)
#
# integer = int(number)
# if integer >= 18:
#     print("You are", color.GREEN + "ELIGIBLE" + RESET, "to vote")
# else:
#     print("You are", color.RED + "NOT ELIGIBLE" + RESET, "to vote")

# PROBLEM 4

# print('Siri, play', color.PURPLE + "Top of My School" + RESET, "by Katherine Lynn-Rose")
# print(color.YELLOW + "Let's check your performance :)" + RESET)
# number = input(color.BLUE + BOLD+ "Enter Your Grade: " + RESET)
#
#
# integer = int(number)
# if integer >= 90:
#     print(color.GREEN + "Excellent" + RESET)
# elif integer >= 80:
#     print(color.GREEN + "Very Good" + RESET)
# elif integer >= 70:
#     print(color.BLUE + "Good" + RESET)
# elif integer >= 60:
#     print(color.YELLOW + "Needs Improvement" + RESET)
# else:
#     integer >= 0
#     print(color.RED + "Failed" + RESET)
# print("\n")
# print(color.CYAN + "Here is the Grading Scale:" + RESET)
# print(color.GREEN + "90-100 | Excellent" + RESET)
# print(color.GREEN + "80-89 | Very Good" + RESET)
# print(color.BLUE + "70-79 | Good" + RESET)
# print(color.YELLOW + "60-69 | Needs Improvement" + RESET)
# print(color.RED + "Below 60 | Failed" + RESET)
#
# PROBLEM 5
# print(color.PURPLE + "How much did you spend today?" + RESET)
# cash = int(input(color.CYAN + "Enter the Amount of Cash: " + RESET))
#
# if cash >= 1000:
#     discount = cash * .10
#     total = cash - discount
#
#     print(color.YELLOW + "Congrats! You have" + RESET, color. GREEN + "10%" + RESET, color.YELLOW + "Discount. Your new total:" + RESET, total)
#
# else:
#     print(color.BLUE + "no discount \ntotal: " + RESET, cash)
# print("")

# PROBLEM 6
# print(color.BLUE + "What's the" + RESET, color.RED + "LARGEST" + RESET, color.BLUE + "number" + RESET )
# number1 = int(input("Enter 1st number: "))
#
# number2 = int(input("Enter 2nd number: "))
#
# number3 = int(input("Enter 3rd number: "))
#
# if  number1 == number2 and number2 == number3:
#     print(color.RED + "THEY'RE ALL EQUAL :0" + RESET)
# elif number1 > number2 and number1 > number3:
#     print(color.RED + "The largest number is " + RESET, number1)
# elif number2 > number1 and number2 > number3:
#     print(color.RED + "The largest number is " + RESET, number2)
# else:
#     number3 > number1 and number3 > number2
#     print(color.RED + "The largest number is " + RESET, number3)

# PROBLEM 7

# salary = int(input(color.CYAN + "What is your salary: " + RESET))
# serviceyr = int(input(color.RED + "Enter your years of service: " + RESET))
#
# if serviceyr >= 10:
#     one = salary + (salary * 0.10)
#     print("Heres your salary bonus: ", one)
# elif serviceyr >= 5 and serviceyr < 10:
#     two = salary + (salary * 0.05)
#     print("Final salary with bonus: ", int(two))
# print("")

# PROBLEM 8

# print("ATM")
# print("1 Balance")
# print("2 Withdraw")
# print("3 Deposit")
# print("4 Exit")
# option = int(input("Enter the number of transaction:"))
# balance = 0
#
# if option == 1:
#     print("Your balance is ₱", balance)
# elif option == 2:
#     WithdrawAmount = int(input("amount of withdrawal: "))
#     withdraw = balance - WithdrawAmount
#     print("Your balance is ", withdraw)
# elif option == 3:
#     DepositAmount = int(input("insert the amount of money to deposit: "))
#     Deposit = DepositAmount + balance
#     print("Your balance is ₱", Deposit)
# elif option == 4:
#     print("Transaction done")
# print("")

# PROBLEM 9

# print("Select your Beverages: ")
# print(color. RED, "1) Coke", RESET)
# print(color.GREEN, "2) Sprite", RESET)
# print(color.YELLOW, "3) Royal", RESET)
# print(color.BLUE, "4) Water", RESET)
# print(color.PURPLE, "5) Coffee", RESET)
#
# option = int(input("Enter the number of the beverage you like: "))
#
# if option == 1:
#     print("You got yourself a glass of", color.RED + "Coke" + RESET)
# elif option == 2:
#     print("You got yourself a glass of", color.GREEN + "Sprite" + RESET)
# elif option == 3:
#     print("You got yourself a glass of", color.YELLOW + "Royal" + RESET)
# elif option == 4:
#     print("You got yourself a glass of", color.BLUE + "Water" + RESET)
# elif option == 5:
#     print("You got yourself a glass of", color.PURPLE + "Coffee" + RESET)
# else:
#     print(color.RED + "You got nothing" + RESET)



# #PROBLEM 10
# print("Zodiac Signs")
# print ("Aries, Taurus, Gemini, Cancer, Leo, Virgo, Libra, Scorpio, Sagittarius, Capricorn, Aquarius, Pisces")
#
# horoscope = (input("what is your horoscope?:"))
#
# if horoscope == "Aries":
#     print("Aries")
#     print("Stability is not built by working overtime and doing everything alone.")
#
# elif horoscope == "Taurus":
#     print("Taurus")
#     print("You can still choose to be lighthearted and approach your circumstances with a different lens than you have been until now.")
#
# elif horoscope == "Gemini":
#     print("Gemini")
#     print("For you, it may just be becoming clearer by the day, even if it is not completely coherent as of now.")
#
# elif horoscope == "Cancer":
#     print("Cancer")
#     print("And yes, you have a lot of options on your table, you have a lot of responsibility and perhaps even a lot of things you need to check off.")
#
# elif horoscope == "Leo":
#     print("Leo")
#     print("Stop with the overthinking overdrive, enough with the sleepless nights, no more obsessing over all that could go wrong.")
#
# elif horoscope == "Virgo":
#     print("Virgo")
#     print("If you have been feeling indecisive about something, it may be time for you to pick, pack up and leave. ")
#
# elif horoscope == "Libra":
#     print("Libra")
#     print("One little pebble at a time filled the crow’s entire pitcher, and the same holds for you.")
#
# elif horoscope == "Scorpio":
#     print("Scorpio")
#     print("A little disappointed by this change of course? Perhaps. But stopping in your tracks? Nah.")
#
# elif horoscope == "Sagittarius":
#     print("Sagittarius")
#     print("It is not that you no longer want your goals—you simply are not desperate for them any longer.")
#
# elif horoscope == "Capricorn":
#     print("Capricorn")
#     print("What needs immediate attention is how your body, mind and soul feel from within. ")
#
# elif horoscope == "Aquarius":
#     print("Aquarius")
#     print("Positive energies surround you, making the day smooth and productive. Things may fall into place as per your expectations.")
#
# elif horoscope == "Pisces":
#     print("Pisces")
#     print("You are blessed with positive lunar energy today. Love is in the air—romance will bloom in your personal life.")
