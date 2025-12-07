dic={'qwerty':26, "city":'karachi',"azerty":26,"country":"pakistan","qwertz":26}

k=26
c=0
for i in dic:
    if dic[i]==k:
        c+=1
 
print("26 occurs ",c," times")
