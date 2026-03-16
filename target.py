#Write a program that takes a list of numbers and a target number, 
# and returns the indices of the 2 numbers that add up to the target

numbers = []
target = None
def readValues(size: int, targetin: int):
    global numbers
    global target
    for i in range(size):
        numbers.append(int(input(f"input the {i+1}th number: ")))
    target = targetin

def findIndices():
    global target 
    for i in range(len(numbers)):
        for j in range(len(numbers)):
             if i !=  j: 
              if numbers[i] + numbers[j] == target:
                print(f"The indices that sum up to the target are {i} and {j}")
                exit()

readValues(int(input("what is the size of the list: ")), int(input("Input the target value: ")))
findIndices()
    