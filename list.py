data = ["Viktor", 28,  123, True]
students = ["Andrew", "Miran", "Artem", "Mark"]
print(students)
# обращение по индексам
print(students[0])
print(students[-1])
print(students[len(students) -1]) #получить последний элемент

#срезы
print(students[1:4])
print(students[:4])
print(students[1:])
print(students[::-1])

# изменение элеметов

numbers = [1,2,3]
numbers[0] = 10
print(numbers)
#основные методы списков
numbers.append(4) # 
print(numbers)
numbers.insert(0,0) 
print(numbers)
numbers.remove(10)
print(numbers)
numbers.pop(0)




#генератор списка
nums = []
for i in range(1,6):
    nums.append(i)
    print(nums)
#короткий вариант генератора
numbers

