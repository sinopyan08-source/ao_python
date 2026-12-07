word = "Python"
print(word)

# индекс 
print(word[0])
print(word[0])
print(word[0])

# срезы

print(word[0:2])
print(word[2:6])
print(word[0:3])
print(word[3:])
print(word[:])

word = "Jython"
print(word)


# методы для строк

# text = "Hello World"
# print(text.upper())
# print(text.lower())
# print(text.capitalize("", "World!")) # заменить первое на второе
# print(text.replace("World", "Hello"))
# print(text.count("o"))#посчитать сколько раз помещается 
# print(text.find("11"))




# answer = input("Введите текст да или нет ")
# if answer.lower() == "да":
#     print("Вы согласились")


# print(len(answer))

#экранированные последовательноости
# print("Hello\nWorld!")
# print("Hello\tworld")
# print("Hello \"world")
# print("Hello \\world")




# words = input("Введите число ")
# text = words.strip().lower().replace(" ", "_")

# count = words.count("o")

# print(words)
# print(count)



# tas 1

grades  = [5,4,3,5,4,5,3]

print(len(grades))
print(sum(grades)/ len(grades))
print(max(grades))
print(min(grades))


#task 2

shopping = ["potato ", "cucumber", "macbook"]
shopping.append("boba")
shopping.append("biba")
shopping.pop(0)
print(shopping)


user_num  = int(input("write num please: " ))
list_num  = [1,2,3,4,5]
if user_num in list_num:
   print("your number is in the list ")
else :
   print("your number isnt in the list")
