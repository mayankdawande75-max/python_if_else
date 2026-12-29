#print("HELLO WORLD")
"""
a = int(input("TELL YOUR FIRST NUMBER - "))
b = int(input("TELL YOUR SECOND NUMBER - "))

if a > b :
    print("a")
else :
    print("b")
"""

"""
char = input("TELL YOUR GENDER(male/female) - ")

if char == "male" :
    print("GOOD MORNING SIR")
elif char == "female":
    print("GOOD MORNING MAM")
else:
    print("INVALID INPUT")
"""
    
"""    
a = int(input("tell your number - "))

if a % 2 == 0 :
    print("EVEN")
else:
    print("odd")
"""
    

"""
name = input("TELL YOUR NAME -_____")
age = int(input("TELL YOUR AGE -_____"))

if age >= 18 :
    print(f"hello {name} your age is {age} you are elligeble to vote")
else:
   print (f"{name} you are not elligeble to vote")
"""


"""
name = input("TELL YOUR NAME -_____")
age = int(input("TELL YOUR AGE -_____"))

if age >= 18 :
    print(f"hello {name} your age is {age} you are elligeble to vote")
elif age <= 17 :
    print(f"unable to vote , eligible after {18-age} years")
else:
    ("invalid input")
"""



"""
year = int(input("tell year - "))      #Type 01

if year % 400 == 0 or (year % 100 != 0 and year % 4 == 0 ):
    print("leap year")
else :
    print("not a leap year")
    """
    
"""
year = int(input("tell year : "))

if year % 100 == 0 or year % 4 == 0 :
    print("not leap year")
elif year % 400 == 0 :
    print("not leap year")
elif year % 4 == 0 :
    print("leap year")
  """
""" 
temp = int(input("what is the temperature -"))
 
if temp < 0 :
    print("FREEZING COOL")
elif 0 < temp <= 10 :
    print("VERY COOL")
elif 10 < temp <= 20 :
    print("cold")
elif 20 < temp <= 30 :
    print("pleasant")
elif 30 < temp <= 40 :
    print("hot")
elif 40 < temp:
    print("very hot")
"""
    
    
"""    
hour = int(input("tell the time - "))

if hour < 0 or hour > 23 :
    print("INVALID HOUR")
elif 5 <= hour <= 11 :
    print("GOOD MORNING")
elif 12 <= hour <= 16 :
    print("GOOD AFTERNOON")
elif 17 <= hour <= 20 :
    print("GOOD EVENING")
else :
    print("GOOD NIGHT")
"""

"""
 #A,B,C three number question
#type 01 

a = int(input("ENTER YOUR FIRST NUMBER - "))
b = int(input("ENTER YOUR SECOND NUMBER - "))
c = int(input("ENTER YOUR THIRD NUMBER - "))

if a == b == c :
    print("all the number are same") 
elif a >= b and b > c :
    print("a is greater")
elif b >= a and  a > c  :
    print("b is greater")
elif c >= b and a<b or b<a :
    print("c is greater")    
"""


#type 02

"""
a = int(input("ENTER YOUR FIRST NUMBER - "))
b = int(input("ENTER YOUR SECOND NUMBER - "))
c = int(input("ENTER YOUR THIRD NUMBER - "))


if a == b and b == c:
    print(" all number are same")
elif a >= b and a >= c : 
    print("a is greater")
elif b >= c and b >= a :
    print("b is grater")
else:
    print("c is greater")"""
    
 
 # MOVIE TICKET QUESTION 
    
"""
age = int(input("tell your age - "))
day = input("day of booking - ")

if age < 0 :
    print("invalid")
elif age < 5 :
    print("free ticket")
elif 5 <= age < 60 :
    if day == "tuesday" or day == "TUESDAY" or day == "Tuesday":
      
        print("DISCOUNT PRICES(50 RUPEES OFF) - 150")
    
    else :
        print("pay 200 rupees")
    
elif age >= 60 :
    if day == "tuesday" or day == "TUESDAY" or day == "Tuesday":
        print("DISCOUNT PRICES(50 RUPEES OFF) - 50")
    else:
        print("pay 100 rupees")
        
"""
"""
username = input(("ENTER USERNAME - "))
password = (input("ENTER PASS - "))

if username == "admin" and password == "1234"  :
    print("LOGIN SUCCESSFUL")
elif username == "admin" :
    if password != "1234" :
        print("WRONG PASSWORD")
    else:
        print("LOGIN SUCCESSFUL")
elif username != "admin" :
    print("USER NOT FOUND")
"""
    
#TYPE 02 TO DO THIS QUESTION
"""
username = input(("ENTER USERNAME - "))
password = (input("ENTER PASS - "))

if username == "admin" :
    if password == "1234" :
        print("LOGIN SUCCESSFULL")
    else:
        print("WRONG PASSWORD")
else:
    print("USER NOT FOUND")
"""
    
    
    
"""
money = input("tell your note - ")
if money == 10:
    print("i will have kurkure - ")
elif money == 20:
    print("i wil choco bar")
elif money == 100:
    print("i will momos")
else :
    print("party")
"""    
    
    
    
    
       #14 CODES COMPLETED IF_ELSE
       
       
#ELECTRICITY BILL CALCULATOR

"""

unit = int(input("NUMBER OF UNIT CONSUMED :: "))

if unit > 0 and unit <= 100 :
    print(f"your electricity bill is {unit*5} rupees")          #15 code
elif unit >= 101 and unit <= 200 :
    print(f"your electricity bill is {unit*7} rupees")
elif unit > 200 :
    bill = unit*10
    print(f"bill is {unit*10}")
    if bill >= 2000 :
        print(f"the discounted bill is {bill-(bill*10/100)}")
    
else :
    print("invalid input")
"""


"""
graduation_percentage = float(input("tell your percentage - "))
experience = int(input("tell your experience - "))
technical_score = int(input("tell your technical score out of 100 - "))

if graduation_percentage >= 60 :
    if experience >= 2 :
        if technical_score >= 60 :
            print("selected")
        else :
            print("rejected")
    elif experience < 2 :
        if technical_score >= 80 :             #16 codes
            print("selected") 
        else:
            print("rejected")    
else:
    print("rejected")            
"""


"""
marks = float(input("enter graduation marks - "))
experience = int(input("tell your experience - "))
score = int(input("tell your technical score out of 100 - "))
if marks >=60:
    if experience >=2:
        
        if score >=60:
            
            print("selected reason : 2 yrs + score above 60")
            
        else:
            print("did not meet the requirement")
    
    else:
        
        if score >=80:
            print("selected reason is goodtech..score above80..")
        else:
            print("rejected low score")
            
else:
    print("rejected did not meet the condition")
    
    
        
"""

"""

ch = input("enter the word - ")    #ch = character 

if len(ch) != 1 and not ch.isalpha or ch != (1,2,3,4,5,6,7,8,9)  :   #17 codes
    print("invalid input")

elif ch in "a,e,i,o,u,A,E,I,O,U" :
    print("vowels")
else :
    print("consonent")
"""

