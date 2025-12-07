dic={1:1,2:4,3:9,"name": "meow","value":5}
print(dic)

print(dic["name"])
dic['name']='bleh'
dic["boost"]=34
print(dic)
print(dic.pop(1))
print(dic)
dic.popitem()
print(dic)
dic.clear()
print(dic)

del dic
print(dic)