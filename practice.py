roll_no = {1,2,3,4,1}
print(roll_no)

#add()

roll_no.add(5)
print(roll_no)



#set operation

set1 = {1, 2, 3 , 4}
set2 = {3, 4, 5,4,6}

#union

new_set = set1.union(set2)
print(new_set)

#intersection

common_set = set1.intersection(set2)
print(common_set)


#difference 

set1 = {1, 2, 3}
set2 = {3, 4, 5}

n = set1.difference(set2)
n2 = set2.difference(set1)
n3 = set2.symmetric_difference(set1)
print(n)
print(n2)
print(n3)


#subset

a = {1,2,3}
b = {1,2}

h = a.issubset(b)
print(h)


superset = b.issuperset(a)
print(superset)