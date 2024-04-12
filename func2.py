# def my_function(*kids):
#   print("The youngest child is " + kids[2])

# my_function("Emil", "Tobias", "Linus")


# def my_function(*args):
#   print("Type:", type(args))
#   print("First argument:", args[0])
#   print("Second argument:", args[1])
#   print("All arguments:", args)

# my_function("Emil", "Tobias", "Linus")


# def my_function(greeting, *names):
#   for name in names:
#     print(greeting, name)
    
# #   functions and scope 

# my_function("Hello", "Emil", "Tobias", "Linus")


# def my_function(*numbers):
#   total = 0
#   for num in numbers:
#     total += num
#   return total

# print(my_function(1, 2, 3))
# print(my_function(10, 20, 30, 40))
# print(my_function(5))


# def my_function(**kid):
#   print("His last name is " + kid["lname"])

# my_function(fname = "Tobias", lname = "Refsnes")


# def my_function(**myvar):
#   print("Type:", type(myvar))
#   print("Name:", myvar["name"])
#   print("Age:", myvar["age"])
#   print("All data:", myvar)

# my_function(name = "Tobias", age = 30, city = "Bergen")


# def my_function(username, **details):
#   print("Username:", username)
#   print("Additional details:")
#   for key, value in details.items():
#     print(" ", key + ":", value)

# my_function("emil123", age = 25, city = "Oslo", hobby = "coding")


# def my_function(title, *args, **kwargs):
#   print("Title:", title)
#   print("Positional arguments:", args)
#   print("Keyword arguments:", kwargs)

# my_function("User Info", "Emil", "Tobias", age = 25, city = "Oslo")

# def my_function(a, b, c):
#   return a + b + c

# numbers = [1, 2, 3]
# result = my_function(*numbers) # Same as: my_function(1, 2, 3)
# print(result)

# def my_function(fname, lname):
#   print("Hello", fname, lname)

# person = {"fname": "Emil", "lname": "Refsnes"}
# my_function(**person) # Same as: my_function(fname="Emil", lname="Refsnes")

# a = 33
# b = 200
# if b > a:
#   print("b is greater than a")

# a = 33
# b = 200
# if b > a:
#     print("b is greater than a") # you will get an error

# is_logged_in = True
# if is_logged_in:
#   print("Welcome back!")


# a = 33
# b = 33
# if b > a:
#   print("b is greater than a")
# elif a == b:
#   print("a and b are equal")

score = 75

# if score >= 90:
#   print("Grade: A")
# elif score >= 80:
#   print("Grade: B")
# elif score >= 70:
#   print("Grade: C")
# elif score >= 60:
#   print("Grade: D")


# age = 25

# if age < 13:
#   print("You are a child")
# elif age < 20:
#   print("You are a teenager")
# elif age < 65:
#   print("You are an adult")
# elif age >= 65:
#   print("You are a senior")


day = 3

if day == 1:
  print("Monday")
elif day == 2:
  print("Tuesday")
elif day == 3:
  print("Wednesday")
elif day == 4:
  print("Thursday")
elif day == 5:
  print("Friday")
elif day == 6:
  print("Saturday")
elif day == 7:
  print("Sunday")



