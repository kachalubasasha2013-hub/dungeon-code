def multiply_list(numbers):
    if not numbers:
        return 0  
        
    product = 1
    for num in numbers:
        product *= num
    return product

print(multiply_list([2, 3, 4]))  