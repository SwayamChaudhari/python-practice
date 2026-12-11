def average(numbers):
    if numbers != []:
        total = 0
        count = 0
        for i in numbers:
            total += i
            count += 1
        return round(total/count,2)
    else:
        return 0

print(average([1, 2, 3]))  
print(average([]))          
print(average([10]))

