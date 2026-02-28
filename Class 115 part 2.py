L = [4,5,1,8,9,10,2]
sum = 0
for i in L:
    sum+=i
print(sum)
average = sum/len(L)
L.sort()
print("smallest element is",L[0])
print("largest element is",L[-1])