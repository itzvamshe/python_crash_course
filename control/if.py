car = 'Audi'
print(car == 'audi') #false

# car.lower() Audi => audi
print(car.lower() == 'audi') # true


age = 19

# and requires both condition to be true.
print(age >= 18 and age < 65) #true


age = 12

if age <4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else: 
    price = 20

print(f'your admission cost is ${price}.')

requested_toppings = ['mushrooms','extra cheese']

if 'mushrooms' in requested_toppings:
    print("adding mshrooms.")
    
if 'pepperoni' in requested_toppings:
    print("adding pepperoni.")
    
if 'extra cheese' in requested_toppings:
    print("adding extra cheese.")


available_toppings = ['mushrooms','olives','green peppers','pepperoni']

requested_toppings = []

if requested_toppings:
    for topping in requested_toppings:
        if topping in available_toppings:
            print(f'Adding {topping}.')
        else:
            print(f"sorry, we don't have {topping}.")
else:
    print('are you sure you want a plain pizaa?')
