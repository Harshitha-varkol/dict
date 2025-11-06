"""d={
    "name":"harshitha",
    "class":"mca"
}
for i in d:
    print(i)
    print(d.keys())
    print(d.values())


dict={
    "name":"ram",
    "city":"hyd",
    "color":"red"
}    
dict["mail"]="@email.com"
print(dict)    

print(dict["city"])
print(dict["mail"])
print(dict.popitem["city"])
"""

dict1=dict()
print(dict1)
dict1={
    "name":"ram",
    "city":"hyd",
    "color":"red",
    "laptop":"hp",
    "fruit":"banana"
}   
dict2=dict( )
print(len(dict1))
# print(dict.clear())
print(dict1.get("color"))
print(dict1.pop("fruit"))
print(dict1.keys())
print(dict1.values())
print(dict1.items())
dict2=dict1.copy()
print(dict2)