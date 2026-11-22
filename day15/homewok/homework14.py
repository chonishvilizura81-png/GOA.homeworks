def count_positive(numbers):
    count = 0
    
    for num in numbers:
        if num > 0:
            count += 1
            
    return count

nums = [ 1, 4, 16, 43, 1, 2, 999, ]
print(count_positive(nums))


def update_stock(stock,order):
    for i in range(len(stock)):
        if stock[i] >= order[i]:
            stock[i] -= order[i]
            
    return stock

stock = [10,20,15]
order = [3,25,5]
print(update_stock(stock,order))





def negative(numbers):
    for i in range(len(numbers)):
        if numbers[i] < 0:
            numbers[i] = 0
            
    return numbers


nums = [5, -3, 8, -1, 0, -7]
print(negative(nums))

                

