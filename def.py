numbers = [2,4,9,3,5]
target = 8
for i in range(len(numbers)):
   for j in range(len(numbers)):
    if i !=  j: 
      if numbers[i] + numbers[j] == target:
       print(i, j)
       exit()