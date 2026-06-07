import random
l= [random.randint(1, 20) for i in range(8)]
print(l)
l.append(17)
l.append(17)
random.shuffle(l)
print(l)    
key= 17
found= False
for i in l:
    if i == key:
      #print('value found')
      found= True
      break
    #else:
        #print('Value not found')
if found:
   print('Value found!', l.index(key))
else:
   print("Value isn't in the list.")
