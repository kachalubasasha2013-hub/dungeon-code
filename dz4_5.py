def remove_element(numbers, target):
    count = numbers.count(target) 
    while target in numbers:
        numbers.remove(target)    
    return count

lst = [1, 2, 3, 2, 4, 2]
deleted_count = remove_element(lst, 2)
print(f"Видалено: {deleted_count}, Новий список: {lst}")