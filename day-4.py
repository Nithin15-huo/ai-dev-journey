# Basic Function

from typing import List


def greet(name: str) -> str:
    message = f"Hello,{name}! Welcome to Day4."
    return message

result = greet("Arjun")
print(result)
result = greet("Sophie")
print(result)



# Example -2 # Function with calculation

def calculate_area(length: float,width: float) -> float:
    area = length * width
    return area

room_area = calculate_area(12.5,8.0)
print(f"Room area: {room_area} sq meters")


# Example 3: Default parameter

def apply_discount(price: float, rate: float = 0.10) -> float:
    discount = price * rate
    final = price - discount
    return round(final, 2)

print(apply_discount(500))
print(apply_discount(500, 0.20))
print(apply_discount(500, 0.05))


# Function using a loop

def calculate_total(prices: list) -> float:
    total = 0
    for price in prices:
        total += price
    return total

my_prices = [120,450,89,300,670]
total = calculate_total(my_prices)
print(f"Total: {total}")


# Function calling another function

def get_grade(mark: int) -> str:
    if mark >= 90:
        return "A"
    elif mark >= 75:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 40:
        return "D"
    else:
        return "F"
    

def print_report(name: str, mark:int) -> None:
    grade = get_grade(mark)
    print(f"{name}: {mark} marks - Grade {grade}")

print_report("Arjun", 85)
print_report("Sophie", 72)
print_report("Alex", 95)



# Challenge - 1

def calculate_gst(price:float , gst_rate: float = 0.18) -> float:
    gst_amount = price * gst_rate
    total_price = price + gst_amount
    return round(total_price,2)

print(calculate_gst(1000))
print(calculate_gst(700))


# challenge - 2

def find_largest(numbers: list) -> int:
    largest = numbers[0]
    for i in numbers:
        if i > largest:
            largest = i
    return largest

list = [23,34,56,67,78,89]
largest = find_largest(list)
print(f"Largest number: {largest}")


# challenge = 3

def is_eligible_for_loan(age: int, monthly_income: float) -> bool:
    if  21 <= age <= 65 and monthly_income >= 25000:
        return True
    else:
        return False
    
print(is_eligible_for_loan(25, 30000))
print(is_eligible_for_loan(20, 30000))
print(is_eligible_for_loan(30, 20000))


# challenge - 4:

def print_invoice(name: str,prices: List, discount_rate:float = 0.10) -> None:
    total = sum(prices)
    discount = total * discount_rate
    final_amount = total - discount
    print(f"Invoice for {name}:")
    print(f"Total: {total}")
    print(f"Discount: {discount}")
    print(f"Final Amount: {final_amount}")



 #project_update

def get_phase(day: int)-> str:
    if day <= 25:
        return "Phase 1 - Python Foundations"
    elif day <= 50:
        return "Phase 2 - Web Backend"
    elif day <= 75:
        return "Phase 3 - Frontend"
    elif day <= 100:
        return "Phase 4 - AI/ML"
    elif day <= 115:
        return "Phase 5 - Full Stack & DevOps"
    else:
        return "Phase 6 - Capstone Projects"
    

def get_progress(day: int,total:int) -> float:
    return round((day / total) * 100 ,1)


def draw_bar(day: int, total: int) -> str:
    bar_length = 30
    filled = int((day / total) * bar_length)

    bar = ""
    for i in range(bar_length):
        if i < filled:
            bar = bar + "█"
        else:
            bar = bar + "░"

    return bar

def show_dashboard(day: int) -> None:
    total_days = 130
    daily_hours = 5

    phase = get_phase(day)
    progress = get_progress(day,total_days)
    bar = draw_bar(day,total_days)
    hours_done = day * daily_hours
    hours_left = (total_days - day) * daily_hours

    print("=" * 48)
    print("  YOUR AI DEVELOPER DASHBOARD")
    print("=" * 48)
    print(f"    Day   {day}   of   {total_days}")
    print(f"  Progress: [{bar}] {progress}%")
    print(f"    Phase   : {phase}")
    print(f"  Hours   :  {hours_done} done / {hours_left}  left")
    print("=" * 48)

show_dashboard(4)




# q1

# A parameter which is a variable which is defined by function
# An argument means it is variable name


# q2

def multiply(a: int, b: int) -> int:
    result = a*b

# here thier is no return so i think it will give null values


# q3

def add(a: int,b: int = 5) -> int:
    return a + b

print(add(3))
print(add(3,10))


# q4

print_report("Alice", 88)
print_report("Bob" , 45)
print_report("Charlie",72)
# don't know why - for the question

# q5 

# No Idea





def calculate_area(Length, Width ):
    Area = Length*Width
    return Area

Length = 35
Width = 25
print(Length * Width)


def check_age(name , age):
    if age >= 18:
        print(f"{name} can vote")
    else:
        print(f"{name} cannot vote yet")

check_age("nithin" , 25)
check_age("sonu", 17)


def print_invoice(customer_name,list_of_prices):
    Total = 0
    for i in list_of_prices:
        Total = Total + i
        
    print(f"Invoice for {customer_name}")
    print(f"Total: ₹{Total}")

print_invoice("Nithin",list_of_prices=[45,56,67,78,89])




def calculate_gst(price , GST =  0.18):
    price = price * GST
    return price

calculate_gst(100)




def find_largest(list_of_numbers):
    largest = list_of_numbers[0]   # start with first number
    for number in list_of_numbers:
        if number > largest:       # if current number is bigger
            largest = number       # update largest
    return largest                 # after loop, return the answer

print(find_largest([3, 7, 2, 9, 1]))



def get_grade(mark):
    if mark >= 90:
        return  "A"
    elif mark >= 75:
        return  "B"
    elif mark >= 60:
        return "C"
    elif mark >= 40:
        return "D"
    else:
        return "F"
    

def print_report(name , mark):
    grade = get_grade(mark)
    status = "PASS" if mark >= 40 else "FAIL"
    print(f"{name}: {mark} marks - Grade {grade} - {status}")


students = [("Alice",88),("Bob",45),("charlie",35),("Diana",91)]


for student in students:
    name = student[0]
    mark = student[1]
    print_report(name, mark)


















    





