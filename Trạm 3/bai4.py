x=5
print(id(x))
x += 1
print(id(x))

lst=[1,2,3]
alias= lst
print(id(lst))
lst.append(4)
print(id(lst))
print(alias)