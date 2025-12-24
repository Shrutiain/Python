my_dict={'apple':120,'banana':40,'grape':50}
print(my_dict)#{'apple': 120, 'banana': 40, 'grape': 50}

my_dict2={'apple':120,'banana':40,'grape':40,'apple':210}
print(my_dict2)#{'apple': 210, 'banana': 40, 'grape': 40}

additonal_fruits={'Kiwi':250,'Orange':200}
my_dict.update(additonal_fruits)
print(my_dict)#{'apple': 120, 'banana': 40, 'grape': 50, 'Kiwi': 250, 'Orange': 200}

my_dict2.update({'Mango':400})
print(my_dict2)#{'apple': 210, 'banana': 40, 'grape': 40, 'Mango': 400}

my_dict2['Mango']=500
print(my_dict2)#{'apple': 210, 'banana': 40, 'grape': 40, 'Mango': 500}


#removing key:value using pop()-for pop() argument is must.
my_dict2.pop('Mango')
print(my_dict2)#{'apple': 210, 'banana': 40, 'grape': 40}

#popitem()- last key:value pair will be removed: popitem() takes no arguments
my_dict2.popitem()
print(my_dict2)#{'apple': 210, 'banana': 40}




#dict is an ordered collection of data.
#In dict we cannot store duplicate keys.
#In dict we can store duplicate values for different keys.
#dict is mutable
