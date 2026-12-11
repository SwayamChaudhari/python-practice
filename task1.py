def average(numbers):
    if not numbers:
        return 0
    else:
        return round(sum(numbers)/len(numbers),2)

print(average([1, 2, 3]))  
print(average([]))          
print(average([10]))


