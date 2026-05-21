# day-3

# loop over a list

fruits = ["mango", "banana", "grapes", "orange"]

print("My fruits:")
for fruit in fruits:
    print(f" - {fruit}")



# range() - itme table

number = 7
print(f"\nTimes table for {number}:")
for i in range(1, 11):
    result = number * i
    print(f"{number} x {i} = {result}")



# enumerate() - numbered list


days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

print("\nWorkweek:")
for index, day in enumerate(days):
    print(f"Day {index + 1}: {day}")


# While loop condition

print("\nCountdown:")

count = 5
while count > 0:
    print(f" {count}...")
    count = count -1
print(" Go!")



# Break - find first even number


print("\nSearching for first even number:")

numbers = [3,7,9,4,11,2]
for num in numbers:
    if num % 2 == 0:
        print(f"First even number found: {num}")
        break


# continue - skip odd numbers

print("\nEven numbers only:")
for i in range(1, 11):
    if i % 2 != 0:
        continue
    print(i)



# challenge 1

print("multiples of 3:")
for i in range(1,31):
    if i% 3 ==0:
        print(i)



# challenge 2

prices = [120,450,89,300,670,210,55]

for i in prices:
    print(i)
    # don't know



# challenge = 3

marks = [72,45,88,91,33,67,55,78]
for mark in marks:
    if mark >= 90:
        print(f"{mark} - A")
    elif mark >= 80:
        print(f"{mark} - B")
    elif mark >= 70:
        print(f"{mark} - C")
    elif mark >= 60:
        print(f"{mark} - D")
    else:
        print(f"{mark} - F")


# challenge 4


""" secret = 7


guess = int(input())

if guess < secret:
    print("Too low , try again")
elif guess > secret:
    print("Too high , try again")
else:
    print(f"Correct! You got it in {guess} guesses")"""




## Project update


def draw_progress_bar(current_day : int, total_days: int) -> None:
    """ Draw a text progress bar using a loop."""
    bar_length = 30
    filled = int((current_day / total_days) * bar_length)
    
    bar = ""
    for i in range(bar_length):
        if i < filled:
            bar = bar + "█"
        else:
            bar = bar + "░"
    
    percentage = round((current_day / total_days) * 100, 1)
    print(f"  Progress: [{bar}] {percentage}%")


# update display_dashboard to call it:

def display_dashboard(day: int) -> None:
    total_days = 130
    daily_hours = 5
    hours_done = day * daily_hours
    hours_left = (total_days - day) * daily_hours

    if day <= 25:
        phase = "Phase 1 - Python Foundations"
    elif day <= 50:
        phase = "Phase 2 - Web Backend"
    elif day <= 75:
        phase = "Phase 3 - Frontend"
    elif day <= 100:
        phase = "Phase 4 - AI/ML"
    elif day <= 115:
        phase = "Phase 5 - Full Stack & DevOps"
    else:
        phase = "Phase 6 - Capstone Projects"

    print("=" * 48)
    print("  YOUR AI DEVELOPER DASHBOARD")
    print("=" * 48)
    print(f"    Day   {day}   of   {total_days}")
    draw_progress_bar(day, total_days)
    print(f"    Phase   : {phase}")
    print(f"  Hours   :  {hours_done} done / {hours_left}  left")
    print("=" * 48)


display_dashboard(3)






#quiz

# q1

for i in range(2,9,2):
    print(i)


# q2

total = 0
numbers = [10,20,30]
for num in numbers:
    total = total + num
print(total)



# q 3

# break means exit the loop immediately
# continue means skip the current iteration and move to the next one

# example

for i in range(1,10):
    if i == 5:
        break
    print(i)

for i in range(1,10):
    if i == 5:
        continue
    print(i)


# q 4

# i did not do


# q5

# enumerate will give you both index and value
# where for loop only gives you the value




secret = 7
tries = 0                        # counter starts at 0

guess = 0                        # start with wrong guess

while guess != secret:           # keep looping until correct
    guess = int(input("Guess a number between 1 and 10: "))

    tries = tries + 1            # count each attempt

    if guess < secret:
        print("Too low, try again")

    elif guess > secret:
        print("Too high, try again")

    else:
        print(f"Correct! You got it in {tries} tries")