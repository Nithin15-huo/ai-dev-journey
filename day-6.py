# day-6.py
students = ["alice","Bob","Charlie","Diana","Edward"]

print(students[0])
print(students[-1])    # Edward
print(students[1:3])   # ["Bob", "Charlie"]
print(students[:2])    # ["Alice", "Bob"]
print(students[2:])



# part - 2 Modifying

marks = [72,45,88,91,33]



marks.append(67)
print(marks)


marks.sort()
print(marks)

marks.reverse()
print(marks)

print(len(marks))
print(max(marks))
print(min(marks))
print(sum(marks))



# part - 3  List Comprehension


prices = [100,250,80,400,150]

prices_with_gst = [round(price * 1.18, 2) for price in prices]
print(prices_with_gst)


expensive =[price for price in prices if price > 150]
print(expensive)


all_marks = [72,45,88,33,91,28,67]
passed = [mark for mark in all_marks if mark >= 40]
print(passed)




# challenge - 1


numbers = [5,12,3,8,19,7,14,2,11,6]

print(numbers[0])
print(numbers[-1])
print(numbers[0:3])
print(numbers[-3:])
numbers.sort()
print(numbers)



# challenge - 2

def filter_passing_students(students):
    return [student for student in students if student[1] >= 40]


students = [
    ("Alice", 88),
    ("Bob", 35),
    ("Charlie", 72),
    ("Diana", 29),
    ("Edward", 91)
]

passed = filter_passing_students(students)
print(passed)
# [('Alice', 88), ('Charlie', 72), ('Edward', 91)]



# challenge 3

def get_price_summary(prices):

    prices = [100,250,80,400,150]

print(prices[2])

print(prices[3])
    
Average = sum(prices)/len(prices)

print(Average)

prices_with_gst = [round(price * 1.18, 2) for price in prices]

print(prices_with_gst)


# challenge - 4

""" def remove_duplicates(numbers , fruits):

    numbers = [1,2,2,3,4,4,4,5]

    
numbers_without_duplicates = [for num in numbers continue if num == num]

fruits_without_duplicates = [for fru in fruits continue if fru == fru]"""


# project_update

def show_completed_topics(day: int) -> None:
    all_topics = [
        "Variables and data types",
        "Conditionals",
        "Loops",
        "Functions Part 1",
        "Functions Part 2 and Git",
        "Lists in depth",
        "Dictionaries",
        "OOP Classes",
        "Error handling",
        "File I/O"
    ]

    completed = all_topics[:day]        # topics done so far
    remaining = all_topics[day:]        # topics still to do

    print("\n  Completed Topics:")
    for topic in completed:
        print(f"    ✓ {topic}")

    if remaining:
        print(f"\n  Up Next: {remaining[0]}")


# Add this call inside show_dashboard():
show_completed_topics(6)



# q1

items = [10,20,30,40,50]

print(items[1:4])
print(items[-2])


# q2

# remove() - it removes permanently a value from a list

# pop() - it removes from a list or tuple and returns 



# q3

result = [x * x for x in range(1, 6)]

# It result the result of squares of 1 to 5

# q4

# no idea


# q5

# we use list comprehension because i think we get output in one line code
# advantage is one line code and quick to get output



    

