#imutable- test number
a = 1000
b = 1000
print("a id:", id(a))
print("b id:", id(b))
print("Is a the same object as b?", a is b)
a = a + 1 
print("a new id:", id(a))
#mutable- test list
list1 = [1, 2, 3]
list2 = list1
print("list1 id:", id(list1))
print("list2 id:", id(list2))
list2.append(4)
print("list1 after appending to list2", list1)
print("Are they same?", list1 is list2)
