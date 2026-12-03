def calculateDistance(a,b):
    arr = ['r','o','y','g','b','v','r','o','y','g','b','v','r']
    start_val = a
    end_val = b
    start_index = arr.index(start_val)
    end_index = arr.index(end_val, start_index+1)

    distance = end_index - start_index

    return distance

with open("input.txt", "r", encoding="utf-8") as file:
    arr = [char for char in file.read() if char not in ("\n", "\r")]

aVal = arr[0]
total = 0

for char in arr[1:]:
    bVal = char
    total += calculateDistance(aVal,bVal)
    print(total)
    aVal=char