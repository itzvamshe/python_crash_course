# list 
bicycles = ['trek','cannondale','redline','specialized']


# accesing elements of list
print(bicycles[0].title()) # Trek (first index)
print(bicycles[-1]) # specialized (last index)

message = f"my first bicycles was a {bicycles[0].title()}."
print(message)


# changing , adding and inserting elements

motocycles = ['honda', 'yamaha','suzuki']

# modify
motocycles[0] = 'ducati'

# add to end
motocycles.append('suzuki')

# insert at beginning
motocycles.insert(0,'honda')

print(motocycles,'end')

# removing elements with del , pop() , remove()

motorcyclecmpy = ['honda','yamaha','suzuki','ducati']

del motorcyclecmpy[1]

last_owned = motorcyclecmpy.pop() # remove and use last item in variable

#too_expensive = 'ducati'
too_expensive = 'suzuki'
motorcyclecmpy.remove(too_expensive) # remove by value but not index
print(motorcyclecmpy,'start')

# sorting  and inspecitng a list

cars = ['bmw','audi','toyota','subaru']

print('temporary',sorted(cars)) # returns a temporary sort list

carscpy = ['bmw','audi','toyota','subaru']
carscpy.sort(reverse=True) # permanent reverse - alphabetical sort
print('permanent',carscpy)

carscpy2 = ['bmw','audi','toyota','subaru']
carscpy2.reverse() # reverse current order
print('reverse',carscpy2)

print(len(cars)) # number of items

numbers = [1,2,3,4]
numbers.reverse()
print(numbers)
