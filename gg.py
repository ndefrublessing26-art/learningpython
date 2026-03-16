def find_pair():
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
    target = int(input("Enter target number: "))
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i != j:
                if numbers[i] + numbers[j] == target:
                    print(i, j)
                    return

find_pair()
