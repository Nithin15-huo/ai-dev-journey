print("Hello, World!")

product = "laptop"
price = 999
Quantity = 5
Total_value = price * Quantity
In_stock = True


def decribe_value(value):
    describe_value(3.14)
    describe_value("hello")
... describe_value(True)
... pass


watch = 2000 
watches_7 = watch * 7
print(watches_7)

discounted_watch = watch * 0.85
print(discounted_watch)

gst_on_discounted_watch = 1700 + 306
print(gst_on_discounted_watch)
final_price = discounted_watch + gst_on_discounted_watch
print(final_price/100)




a = [1,2,3]
b = a.copy()
b.append(99)
print(a)

a = [1,2,3]
b = a
b.append(99)
print(a)
# the difference is for b = a.copy() a = [1,2,3]
# but for b = a a = [1,2,3,99]


print(type(True))
print(True + True + False)

# it print 2 because in python True is 1 and False is 0 so True + True + False = 1 + 1 + 0 = 2

# / gives the quotient of the division with int and float

# // gives the quotient of the division with int and float but it rounds down to the nearest integer


# don't know about type ints

# Indentation error comes when there is space when it is not required 
# when it is needed then the space between them is 4 spaces
 

