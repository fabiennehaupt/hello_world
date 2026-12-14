'''Every week, you count the butterflies on a meadow transect. 
The counts of 10 weeks:
counts = [12, 18, 25, 31, 22, 40, 37, 29, 15, 9]
a) Print the count of the first week, 
the count of the last week and the number of weeks

b) Print the highest and the lowest count

c) The count of week 6 is wrong: it is 34, not 40. 
Correct it in the list. Then add the count of week 11 at the end: 6
butterflies. Print the list

d) Sort the list and print it. Then print the first element again. 
Is it still the count of week 1?'''

counts = [12, 18, 25, 31, 22, 40, 37, 29, 15, 9]

#a)
print(counts[0])
print(counts[-1])
print(len(counts))

#b)
print(min(counts))
print(max(counts))

#c)correct position 5
print(counts)
counts[5]=34
print(counts)

#append=> add something to the list
counts.append(6)
print(counts)

#d)
counts.sort()
print(counts)
print(counts[0])