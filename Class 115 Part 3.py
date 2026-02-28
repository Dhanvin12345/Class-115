numbers = [1,2,3,4,5]
print(numbers[3])

numbers.append(9)
print("after append operation",numbers)
numbers.insert(2,8)
print("after insert operation",numbers)
numbers.pop(1)
print("after pop operation",numbers)
numbers.remove(9)
print("after remove operation",numbers)

triples = [1,2,3] * 4
print(triples)

aList = [100,200,300,400,500]

aList = aList[::-1]
print(aList,"\n")