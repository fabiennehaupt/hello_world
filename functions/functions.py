#today the goal is to write our own functions <3

#def survey()
#   print("survey done!")
#   return True #ends function
#
#print(survey()) # calls survey()
#>>> survey done!
#>>> True


'''def eggs(a, b, clutch):
    """Return the total number of eggs from two sources and a clutch count.""" #Doc string > describes in one senctence, what the function does
    return (a + b) * clutch

print(eggs(5, 3, 4))

def eggs(a, b, clutch=6): #default value for clutch defined.
    """Return the total number of eggs from two sources and a clutch count."""
    return (a + b) * clutch'''


#ex1: fish condition: 

def condition_factor_K (weight,lenght):
    """ Return the confition factor k for how well a fish is fed (Fulton)
     weight is in gramms, length in cm, 

     K=100*W/L**3
       """
    return 100 * (weight/lenght**3)


trout = print(f"trout: {condition_factor_K(weight=250,lenght=28):.2f}")

perch = print(f"perch: {condition_factor_K(180,25):.2f}")

def print_condition (weight : float ,lenght :float) -> int:
    """Print the Fulton condition factor for a fish.

    Weight is in grams, length is in centimeters, and K = 100 * W / L**3.
    """
    print(f"fulton condition factor: {100 * (weight / lenght**3):.2f}")
    return True

print_condition(250, 28)
########################################
#ex2 flower meadow: 
print("exercise 2: flower meadow")
'''
You sow a flower meadow. You want 300 plants per m2, but only 80 % of the seeds germinate:
seeds = area · plants per m2 / germination rate
a) Write a function seeds_needed(area, density=300, germination=0.8). How many seeds do you need
for 50 m2?
b) Call the function for 50 m2 with 360 plants per m2. Then call it for 50 m2 with a germination rate of 0.6 and the
default density: use a keyword argument. Does seeds_needed(germination=0.5, area=10) work, too?
c) What happens with seeds_needed(density=200)? And if you change the first line to def
seeds_needed(area=50, density, germination=0.8):? Read the error messages
'''

#a)
def seeds_needed (area, density = 300 , germination = 0.8):
    """
    Calculate the number of seeds needed for a given area, 
    density, and germination rate.

    density is the number of plants per m2 (default value = 300), 
    and germination is the proportion of seeds that will germinate (default value = 0.8).
    """
    print(f"seeds needed for {area} m2: {area * density / germination}")
    return True

print(seeds_needed(50))

#ODER: 

def seeds_needed(area, density=300, germination=0.8):
    """Return the number of seeds needed for an area (m2), given plant density
    per m2 (default 300) and germination rate (default 0.8)."""
    return area * density / germination

print(seeds_needed(50))   

#b) using keywords in function calls
print(seeds_needed(50, 360))                  # 22500.0
print(seeds_needed(50, germination=0.6))      # 25000.0, Keyword-Argument
print(seeds_needed(germination=0.5, area=10)) # 6000.0, geht: bei Keywords ist die Reihenfolge egal


#c)
#print(seeds_needed(density=200))# ERROR
# -> TypeError: missing 1 required positional argument: 'area'
# def seeds_needed(area=50, density, germination=0.8):
# -> SyntaxError: parameter without a default follows parameter with a default
#    (Parameter ohne Default dürfen nicht nach Parametern mit Default kommen)

##################
#ex3: 
"""
During a point count, you record the birds you see in several
steps. The function record should add them to total
a) Run the program. Which error do you get? Why?
b) Correct the function with the keyword global. What does
the program print now?
c) Now without global: change record so that it gets the old
total as an argument and returns the new total. Call it like
this: total = record(total, 3)"""
########

total = 0 #wird überdeckt, wenn es die lokale variable total in der funktion gibt, deshalb muss man global angeben damit er noch sucht

#a,b)
def record (birds):
    global total
    total = total + birds

record(3)

record(5)

print(total)

#UnboundLocalError: cannot access local variable 'total' where it is not associated with a value

#c)


def record (total,birds):
    total = total + birds

total=0
record(total,3)

record(total,5)

print(total)

###########################
#ex4: rabbit pairs
###########################

'''
Fibonacci (1202): in month 1, there is one young pair of rabbits. 
From its 2nd month on, every pair gets one new pair
per month, and no rabbit dies. 

    So in month 1 and 2, there is 1 pair, and from month 3 on:
    pairs(n) = pairs(n − 1) + pairs(n − 2)

a) Write a recursive function rabbit_pairs(month). 
Print the numbers of pairs for the months 1 to 12 in one line

b) Which lines of your function are the base case? 
Put a # in front of them and run the program again. What happens?

c) Count with a global variable calls how often rabbit_pairs is called 
when you compute month 25
'''


#a)pairs(n) = pairs(n − 1) + pairs(n − 2)
def rabbit_pairs(month):
    if month >= 3:
        return rabbit_pairs(month - 1) + rabbit_pairs(month - 2)
    # Base case: the first two months each have one pair.
    return 1

for month in range(1, 13):
    print(rabbit_pairs(month), end=" ")
print()

#b)

#c)

calls = 0

def rabbit_pairs(month):
    global calls      # lets the function change the outer variable
    calls += 1
    if month >= 3:
        return rabbit_pairs(month - 1) + rabbit_pairs(month - 2)
    # Base case: the first two months each have one pair.
    return 1            

rabbit_pairs(25)
print(calls)