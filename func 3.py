# a = 200
# b = 33
# if b > a:
#   print("b is greater than a")
# elif a == b:
#   print("a and b are equal")
# else:
#   print("a is greater than b")


# a = 200
# b = 33
# if b > a:
#   print("b is greater than a")
# else:
#   print("b is not greater than a")



# number = 7

# if number % 2 == 0:
#   print("The number is even")
# else:
#   print("The number is odd")

# temperature = 22

# if temperature > 30:
#   print("It's hot outside!")
# elif temperature > 20:
#   print("It's warm outside")
# elif temperature > 10:
#   print("It's cool outside")
# else:
#   print("It's cold outside!")


# username = "Emil"

# if len(username) > 0:
#   print(f"Welcome, {username}!")
# else:
#   print("Error: Username cannot be empty")


# age = 25
# is_student = False
# has_discount_code = True

# if (age < 18 or age > 65) and not is_student or has_discount_code:
#   print("Discount applies!")



# temperature = 25
# is_raining = False
# is_weekend = True

# if (temperature > 20 and not is_raining) or is_weekend:
#   print("Great day for outdoor activities!")


# username = "bfdvhn"
# password = "secret123"
# is_verified = True

# if username and password and is_verified:
#   print("Login successful")
# else:
#   print("Login failed")


# x = 1

# if x > 10:
#   print("Above ten,")
#   if x > 20:
#     print("and also above 20!")
#   else:
#     print("but not above 20.")
# else:
#   print("huhu")
# # In this example, the inner if statement only runs if the outer condition (x > 10) is true.


# score = 85
# attendance = 90
# submitted = False

# if score >= 60:
#   if attendance >= 80:
#     if submitted:
#       print("Pass with good standing")
#       if score == 85:
#         print("topper")
#     else:
#       print("Pass but missing assignment")
#   else:
#     print("Pass but low attendance")
# else:
#   print("Fail")


# temperature = 25
# is_sunny = True

# if temperature > 20:
#   if is_sunny:
#     print("Perfect beach weather!")


# temperature = 25
# is_sunny = True

# if temperature > 20 and is_sunny:
#   print("Perfect beach weather!")





# score = 92
# extra_credit = 5

# if score >= 90:
#   if extra_credit > 0:
#     print("A+ grade")
#   else:
#     print("A grade")
# elif score >= 80:
#   print("B grade")
# else:
#   print("C grade or below")


day = 4
match day:
  case 1:
    print("Monday")
  case 2:
    print("Tuesday")
  case 3:
    print("Wednesday")
  case 4:
    print("Thursday")
  case 5:
    print("Friday")
  case 6:
    print("Saturday")
  case 7:
    print("Sunday")