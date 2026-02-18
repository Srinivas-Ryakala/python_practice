class lamda_functions:

    sum=lambda a,b:a+b

    print(sum(19,8))

    s=lambda a,b:(a+b,a-b)
    add,diff=s(10,3)
    print(f"add:{add}")
    print(f"diff:{diff}")

    students=[("srinu",23),("Mahesh",26),("Praveen",25)]
    sorted_students=sorted(students,key=lambda x:x[1])
    print(sorted_students)

