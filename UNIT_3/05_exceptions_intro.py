#ValueError: invalid literal for int() with base 10: 'abc'

# text = input("Enter a reading: ")
# try:
#     value = int(text)
#     print("doubled:", value *2)
# except ValueError:
#     print("That was not a whole number.")
# print("program continues")
#---------------------------------------------------------------
# print("1. before try")
# try:
#     print("2. inside try, before the risky line")
#     x = 10/0
#     print("3. inside try, after the risky line")
# except ZeroDivisionError:
#     print("4. inside except")
# print("5. after the whole try statement")
#-----------------------------------------------------------
# try:
#     v_min = float(input("v_min: "))
#     v_max = float(input("v_max: "))
#     gain = 5.0/(v_max - v_min)
#     print("gain =", gain)
# except ZeroDivisionError:
#     print("flat sensor: v_max equals v_min")
# except ValueError:
#     print("numeric input required")
#----------------------------------------------
# try:
#     speed = float(input("speed: "))
#     eta = 120/speed
#     print("eta:", eta)
# except ZeroDivisionError:
#     print("speed cannot be zero")
# except:
#     print("something went wrong")
#-----------------------------------------------------------------------------------
# try:
#     value = float(input("reading: "))
#     print("scaled:", vlaue * 2) #vlaue is written on purpose to check the error handling
# except ValueError:
#     print("please enter a number")
#-------------------------------------------------------------------------------------
'''
    WRITE A PROGRAM THAT READS 2 NUMBERS, PRINTS THEIR QUOTIENT. HANDLE ValueError AND 
    ZeroDivisionError WITH DIFFERENT MESSAGES"
'''

# try:
#     v1 = float(input("Enter 1st number: "))
#     v2 = float(input("Enter 2nd number: "))
#     q = v1/v2
#     print("Quotient is: ", q)
# except ZeroDivisionError:
#     print("cannot divide by zero")
# except ValueError:
#     print("please enter a number")
#-------------------------------------------------------
# WITHOUT EXCEPTION HANDLING
# def parse(text):
#     return int(text)
#
# def load_reading(text):
#     return parse(text)*2
#
# def main():
#     print(load_reading("21"))
#     print(load_reading("x"))
# main()
#WITH EXCEPTION HANDLING:
def parse(text):
    return int(text)

def load_reading(text):
    return parse(text)*2

def main():
    for text in ["21", "x", "5"]:
        try:
            print(text, "->", load_reading(text))
        except ValueError:
            print(text, "is not a number")
main()
