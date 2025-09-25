# list->tuple:-
my_list=[1,2,3,4]
my_tuple=tuple(my_list)
print(my_tuple)
print(type(my_tuple))

# tuple->list:-
my_tuple=(5,6,7,8,)
my_list=list(my_tuple)
print(my_list)
print(type(my_list))

# list->set:-(Remove Duplicates)
my_list=[1,2,2,2,3,3,4,5]
my_set=set(my_list)
print(my_set)
print(type(my_set))

# set->list:-
my_set=(10,20,30,40)
my_list=list(my_set)
print(my_list)
print(type(my_list))

# Dictionary->list of key:-
student={'name':'koushik','Age':'18','grade':'A'}
keys_list=list(student.keys())
print(keys_list)

# Dictionary->list of values:-
student={'name':'koushik','Age':'18','grade':'A'}
values_list=list(student.values())
print(values_list)

# Dictionary->list of items:-
student={'name':'koushik','Age':'18','grade':'A'}
items_list=list(student.items())
print(items_list)