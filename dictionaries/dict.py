# creating

alien_0 = {
        'color': 'green',
        'points': 5

        }
alien_0['x_position'] = 0
alien_0['y_position'] = 25

print(alien_0['color'])


# modifying or updating existing value
alien_0['color'] = 'yellow' 

# remove key-value pair permenantely
del alien_0['points']

# look up
point_value = alien_0.get('points','no point value assigned.')
print(point_value)


# looping
favorite_languages = {
        'japan' : 'japanese',
        'india' : 'hindi',
        'usa' : 'english'
        }

for name,language in favorite_languages.items():
    print(f'{name.title()}:{language.title()}')

for name in sorted(favorite_languages.keys()):
    print(name.title())


data = {
        'student':'ravi',
        'age':'20',
        'father':'ram',
        'mother':'sita'
        }

for value in set(data.values()):
    print(value.title());


# looped dictinaries

aliens = []

for number in range(30):
    aliens.append({'color':'green',
                   'points':5,
                   'speed':'slow'
                   })

print(aliens)

#
# example
# pizza = {'crust': 'thick',
#          'toppings':['mushrooms','extra cheese']
#          }
# users = {'aeinstein': {'first':'albert','last':'einstein'}}
