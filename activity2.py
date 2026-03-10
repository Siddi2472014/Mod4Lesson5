se1={1,2,3,4,5}
se2={'a','b','c','d','e'}
se3=(zip(se1,se2))
print(list(se3))

l1=[1,2,3,4,5]
l2=['a','b','c','d','e']
l3=(zip(l1,l2))
print(list(l3))

for i in zip(l1,l2[::-1]):
    print(i)