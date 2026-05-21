weather = "cloudy"

if weather == "raining":
    print("Don't forget to take an umbrella!")
elif weather == "cloudy":
    print("It might rain today, consider taking an umbrella.")
else:
    print("The weather looks clear, no need for an umbrella.")



# "=" means assignment operator where it is assigned a value

# "==" means comparision operator where it is comparing



##   day -2 conditionals practice


# simple age check

age = 25

if age >= 18:
    print("you can vote")
else:
    print("you cannot vote yet")


# example - 2

# Grade Calculator

marks = 95

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 40:
    grade = "D"
else:
    grade = "F"


print(f"Your grade is: {grade}")



# combining conditions


temperature = 35
is_raining = False
if temperature > 30 and not is_raining:
    print("Hot and sunny - drink water")
elif temperature > 30 and is_raining:
    print("Hot but rainy - stay indoors")
elif temperature < 15:
    print("Cold - wear a jacket")
else:
    print("Nice weather")



# challenge 1 -- Basic

age = 65

if age < 12:
    print("you are a child and the cinema ticket price is 100 rupees")

elif age >= 12 and age < 59:
    print("you are an adult and the cinema ticket price is 200 rupees")

elif age >= 60:
    print("you are a senior citizen and the cinema ticket price is 150 rupees")



# challenge 2 -- Medium

age = 16
monthly_income = 17000

if age < 21 and monthly_income >= 25000:
    print(" Rejected you are too young")
elif age < 21 and monthly_income < 25000:
    print(" Rejected your income is too low and you are young")
elif 21 < age < 60  and monthly_income < 25000:
    print(" rejected your income is too low")
elif age > 60 and monthly_income < 25000:
    print(" rejected your income is too low and you are old")
elif age > 60 and monthly_income >= 25000:
    print(" Rejected you are too old")
else:
    print("Congratulations! You are eligible for the loan.")



# Challenge 3 Harder



light_color = "green"

is_raining = True

if light_color == "red":
    print("Stop")
elif light_color == "yellow":
    print("get_ready")
elif light_color == "green" and  is_raining == True:
    print("Drive carefully — wet roads")
elif light_color == "green" and not is_raining == False:
    print("Go")
else:
    print("Unknown signal - stop the car")



# challenge - 4 tough 

order_amount = 1500

if order_amount < 500:
    print("no discount")
elif order_amount >= 500 and order_amount < 999:
    print("5% discount")
elif order_amount >= 1000 and order_amount < 2999:
    print("10% discount")
else:
    print("20% discount")


# project

# dashboard.py - Day 2 Update
# Now the dasboard detects the phase automatically


day_number = 2
total_days = 130
daily_hours = 5


# calculate the progress

day_number = 2
total_days = 130
daily_hours = 5

# calculate the progress

hours_done = day_number * daily_hours
hours_left = (total_days - day_number) * daily_hours
progress = (day_number / total_days) * 100


# Detect current phase - your code figures this out

if day_number <= 25:
    phase = "Phase 1 - python fundations"
elif day_number <= 50:
    phase = "Phase 2 - web Backend"
elif day_number <= 100:
    phase = "Phase 3 - AI/ML"
elif day_number <= 115:
    phase = "phase 5 - Full Stack & Devops"
else:
    phase = "phase 6 - Capstone Projects"


# Motivation message based on progress

if progress < 25:
    message = "Early days . Build the habit first."
elif progress < 50:
    message = "Getting stronger. Keep showing up."
elif progress < 75:
    message = "past halfway . Don't stop now."
else:
    message = "Final stretch . Finish strong."


#Display everything

print("=" * 45)
print(" YOUR AI DEVELOPER DASHBOARD")
print("=" * 45)
print(f"Day {day_number} of {total_days}")
print(f"Hours done: {hours_done} hours")
print(f"Hours left: {hours_left} hours")
print(f"Progress: {progress:.2f}%")
print(f"Current Phase: {phase}")
print(f"Motivation: {message}")
print("=" * 45)




# q1

x = 15
if x > 20:
    print("A")
elif x > 10:
    print("B")
elif x > 5:
    print("C")
else:
    print("D")


# q2

score = 80
if score == 80:  # it must be "==" not "="
    print("Good")  



# q3

number = 15

if 10 < number < 20:
    print("Number is between 10 and 20")
else:
    print("Number is not between 10 and 20")


# q4
# if i keep day number 50
# then it is phase 2 and the message will be "Getting stronger. Keep showing up."


# if i keep day number 51
# then it is phase 3 and the message will be "past halfway . Don't stop now."



# q5

# don't know



