temp_input=int(input("Please enter the temperature which is outside to select your outfit!  "))
print(temp_input)

if temp_input>20:
    outfit="Shirt"
    print("The selected outfit is:",outfit)
else:
    outfit="Jacket"
    print("The selected outfit is:", outfit)

rain_or_not=input("Is it raining or not? (Yes/ No):")
if rain_or_not =="Yes":
    print("An umbrella is required since it's raining if not ur cooked")
else:
    print("Nah ur good you don't need an umbrella")

wind_speed=int(input("Please enter the wind speed km/h:"))
if wind_speed>20:
    wind_breaker_yes="you need a windbreaker"
    print("Ahh looks like:",wind_breaker_yes)
else:
    wind_breaker_no="actually nah your good"
    print("Hmm let me see,",wind_breaker_no)

has_puddles=input("Are there any muddy puddles? (Yes/No):")
if has_puddles=="Yes":
    shoes_type="Boots"
    print("The shoe type you will wear is:",shoes_type)
else:
    shoes_type="Sneakers/Sports Shoes"
    print("The show type you will be wearing is:",shoes_type)

print("")
print("Weather check complete!")

print("=====YOUR FINAL OUTFIT IS=====:")
print("The outfit is:",outfit)
print("Is the umbrella needed or not?:",rain_or_not)
print("Do you need the windbreaker?:",wind_speed)
print("What tpe of shoes is needed?:",shoes_type)
