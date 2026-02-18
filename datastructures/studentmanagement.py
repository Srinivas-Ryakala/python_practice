students={
    101:{"name":"Srinivas","marks":[85,95,92]},
    102:{"name":"Mahesh","marks":[98,98,92]},
    103:{"name":"Rohith","marks":[90,90,83]},
    104:{"name":"Vijay","marks":[69,90,99]},
    105:{"name":"Ramya","marks":[12,89,76]},
    106:{"name":"Vikram","marks":[90,90,99]}
}

#report
for sid,details in students.items():
    marks=details["marks"]
    total=sum(marks)
    avg=total/len(marks)
    print(f"ID:{sid},Name:{details['name']},Total:{total},Avg:{avg}")

#find topper
topperid=None
topscore=0
for sid,details in students.items():
    total=sum(details['marks'])
    if total>topscore:
        topperid=sid
        topscore=total

print(f"Topper:{students[topperid]['name']},with score {topscore}")
