lines=[1,99,7]
match lines:
    case [x]:
        print("One line")
    case[x,y]:
        print("Two lines")
    case[x,y,z] if x+y>z and x+z>y and z+y>x:
        print("A triangle")
    case _:
        print("Other")