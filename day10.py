l1 = [40,71,35,11,69,21]
n = len(l1)
largest = l1[0]
for i in range (0,n):
    if(l1[i] > largest):
        largest = l1[i]
print("Largest element in list:", largest)