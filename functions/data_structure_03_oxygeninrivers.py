'''
The oxygen content of three Franconian rivers, 
in mg per litre:
oxygen = {"Main": 7.9, "Tauber": 9.1, "Saale": 6.4}

a) Print the oxygen content of the Tauber


b) Add the river Sinn with 8.3 mg per litre. 
The value of the Saale is wrong: it is 6.8. 
Correct it. Print the dictionary

c) Print each river with its value, one per line, 
like this:
Main: 7.9 mg/l


d) Print the value of the river Regnitz with oxygen
["Regnitz"]. What happens? Why?

'''
oxygen = {"Main": 7.9, "Tauber": 9.1, "Saale": 6.4}

#a)
print(oxygen["Tauber"])

#b)
#adding an element in a dictionary:
oxygen["Sinn"] = 8.3
print(oxygen)
#updating an element in a dictionary
oxygen["Saale"] = 6.8
print(oxygen)

#c)
print("oxygen content of rivers:")
print("Main:", oxygen["Main"])
print("Saale:", oxygen["Saale"])
print("Sinn:",oxygen["Sinn"])
print("Tauber:",oxygen["Tauber"])

#print(oxygen["Regnitz"])#KeyError: 'Regnitz'

