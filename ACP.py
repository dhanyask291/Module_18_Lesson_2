hw_input=int(input("Please enter your homework time in minutes!"))
if hw_input>60:
    plan="Start homework now!!!!"
    print("It's gonna be a long time sooo:",plan)
else:
    plan="just finish it quickly!"
    print("Oh nahh your good it's gonna be pretty short but,",plan)

free_input=input("Will you have free time after homework? (Yes/No):")

if free_input=="Yes":
    print("Finally you can have some time to do your favourite hobbies! but REMINDER: better pick one quick!")

print("")
print("=====DAILY PLAN=====")
print("The amount of hw minutes is:",hw_input)
print("Your plan is:",plan)
print("If you have free time or not?:",free_input)