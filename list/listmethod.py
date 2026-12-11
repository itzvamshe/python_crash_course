magicians = ['alice','david','carolina']

# accessing 1 item of a list
for magician in magicians:
    print(f'{magician.title()}, that was a great trick!');
    print(f"I can't wait to see your next trick, {magician.title()}.\n")

print("Thank you, everyone. that was a great magic show!")

# list is constructor and range is a function with generate numbers range(start,stop,step-count)
# range return object 
numbers = list(range(1,6))
even_numbers = list(range(2,11,2))

print(numbers)
print(even_numbers)


squares = [] # empty list

# appppend function adds element at last of the specified list
for value in range(1,11):
    squares.append(value ** 2)


print(squares)


# list comprehension

squares_list = [value**2 for value in range(1,11)]

print(squares_list,'square list')

#slicing or indexing

players = ['charles','martina','michael','florence','eli']
print('first three',players[0:3])
print('last three',players[-3:])

# makes a duplicate or copy of original not shared reference
friend_foods = players[:]

print('freind_foods',friend_foods)

#tuples

dimensions = (200,50)

for dimension in dimensions:
    print(dimension)


# if we try dimensions[0] = 250 it will raise typeerror tuple is immutable
# if we initalize total value its a new tuple
dimensions = (400,100)
for dimension in dimensions:
    print(dimension)


