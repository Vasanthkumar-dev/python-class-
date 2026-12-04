# def average_speed(distance_text, time_text):
#     try:
#         speed = float(distance_text)/float(time_text)
#     except ValueError:
#         print("invalid number")
#     except ZeroDivisionError:
#         print("time cannot be zero")
#     else:
#         print("speed = ", speed, "m/s") #ONLY when nothing
#     finally:
#         print("[sensor released]")
#
# print("case 1:"); average_speed("100", "20")
# print("case 2:"); average_speed("100", "0")
# print("case 3:"); average_speed("abc", "20")
#-----------------------------------------------------------------
# def read_sensor():
#     try:
#         print("reading sensor")
#         return 42
#     finally:
#         print("finally runs before the value is handed back")
#
# print("got:", read_sensor())
#---------------------------------------------------------------
# for text in ["42", "abc", ""]:
#     try:
#         print(int(text))
#     except Exception as e:
#         print(type(e).__name__, "->", e)
#------------------------------------------------------------
# for pair in [("10", "2"), ("1", "0"), ("ten", "2")]:
#     try:
#         print(int(pair[0])/int(pair[1]))
#     except (ValueError, ZeroDivisionError) as e:
#         print("bad input:", type(e).__name__)
#---------------------------------------------------------------------
# def set_heading(degrees):
#     if not 0 <= degrees < 360:
#         raise ValueError(f"heading must be 0-359, got {degrees}")
#     print("heading set to", degrees)
#
# set_heading(90)
# try:
#     set_heading(400)
# except ValueError as e:
#     print("rejected:", e)
#-----------------------------------------------------------------------------

def get_percentage(n):
    return n
while True:
    try:
        num = int(input("Enter a number: "))
        if not 0 <= num <=100:
            print(num)
        else:
            break
    except ValueError:
        print("invalid number")
    finally :print("Value_accepted")
#----------------------------------------------------------------------------------


