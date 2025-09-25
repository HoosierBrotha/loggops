a = 18
b = 16

# ==, !=, >, <, >=, <=
#take two things and return true or false

print(a > b)

#logival operators
#not: reverse the boolean value. So true becasue false,
#or false become true

is_raining = bool(input("Is it raining?: leave blank for false. type something for true: "))

is_not_raining = not is_raining

print(f"is it not raining: {is_not_raining}?")

iss_raining = True
is_sunny = True

is_rainbow = iss_raining and is_sunny

#[and] truth table
# a  b (a nd b)
# T T F
#T F F
#F T F
#F F F
#sort
over_18 = False
has_good_grades = False

discount = over_18 or has_good_grades
print(discount)







print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()

temperature = 80
is_raining = True
is_snowing = True
if temperature > 75 and not is_raining:
    print("wear shorts and a t-shirt!")
else:
    if temperature <= 32 or is_snowing:
        print("Wear a coat and boots!")
    else:
        print("dress comfortably!")

#       Try: temp=80, raining=False, snowing=False
#       Try: temp=25, raining=False, snowing=True
#       Try: temp=60, raining=True, snowing=Falseaaad