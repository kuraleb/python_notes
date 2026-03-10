my_dict = {'Rinat': 1989,
          'Adel': 2003,
          'Nazar': 2022}
print(my_dict)
print(my_dict['Nazar'])

def get_year_of_birth(dictionary,name):
    if name not in dictionary:
        return 'Такого имени нет в словаре'
    return my_dict[name]

print(get_year_of_birth(my_dict, 'Arthur'))

my_dict.update({'Arthur': 1997, 'Nikita': 2000})

def remove_name(dictionary, name):
    if name not in dictionary:
        return 'Такого имени нет в словаре'
    else:
        buffer_dict = {}
        for key in dictionary:
            if key != name:
                buffer_dict.update({key: dictionary[key]})
        return buffer_dict
    
my_dict = remove_name(my_dict, 'Rinat')
print(my_dict)

my_set = {'Rinat', 'Adel', 'Nazar', 'Arthur', 'Nikita', 'Luka', 'Boris', 'Rinat'} 
print(my_set)
my_set.update(['Dmitry', 'Yana', 'Vladislav'])

def remove_name_from_set(set_names, name):
    if name not in set_names:
        return 'Такого имени нет в множестве'
    else:
        new_set = set_names.difference({name})
        return new_set

my_set = remove_name_from_set(my_set, 'Boris')
print(my_set)