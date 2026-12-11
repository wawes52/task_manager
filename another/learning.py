# print("hi my name is Danyl")


# name = "Danyl"
# age = 18
# print("my name is", name)
# print(name, age)

# name = input("Как тебя зовут? ")
# age = input("Сколько тебе лет? ")

# print("Твое имя", name, "Твой возраст ", age)

# name = input("Как тебя зовут? ")
# age = input("Сколько тебе лет? ")

# print("Твое имя", name, "Твой возраст ", age)


# fruits = ["apple", "banana", "cherry"]
# fruits.append("mango")
# print(fruits[0])


# age = ["20", "19"]
# name = ["Oleg","Mihael",]
#
# names = input("Enter your name: ")
# name.append(names)
#
# ages = input("Enter your age: ")
# age.append(ages)
# for n, a in zip (name, age):
#
#     print(f"{names} - {a} years old")


# num1 = input("Enter a number")
# num2 = input("Enter another number")
#
# num= int(num1)
# number= int(num2)
#
# print(num + number)


# age = input("What is your age?")
# age = int(age)
# if age >= 18:
#     print("Доступ разрешён")
# elif age >= 13 and age <= 17:
#     print("Только с родителями")
# else:
#     print("Доступ запрещён")


# pass1 = input("Enter your password: ")
# if pass1 in ("qwerty123", "1234", "1111")  or len(pass1) < 8:
#     print("Password is too short <8 symbol /easy pass")
# elif pass1 == "12345678":
#     print("доступ разрешен")


# number = input("Enter a number: ")
# number = int(number)
#
# if number == 0:
#     print("это ноль")
# elif number < 0:
#     print("Отрицательно число")
# elif number % 2 == 0:
#     print("Положжительно чётное")
# else:
#     print("Положительное нечётное")


# attempts = 0
# number = -1  # любое значение, кроме 0, чтобы цикл запустился хотя бы раз
#
# while number != 0:
#     number = int(input("Введи число (0 чтобы закончить): "))
#     attempts = attempts + 1


# total = 0
# n = 0
# while n >= 0:
#
#     n = int(input("Enter a number: -1 for stop "))
#     if n <= -1 :
#         print(f"Сумма всех чисел: {total}")
#         break
#     else:
#         total = total + n


# secret = 2
# guess = 0
# while guess != secret:
#     guess = int(input("guess secret number: "))
#     if guess == secret:
#         print("you guessed right")
#         break
#     elif guess < secret:
#         print("больше")
#
#     elif guess > secret:
#         print("меньше")


# score = 0
# enter = 1
# while enter != 0:
#     enter = input("+ = добавить 10 очков / - = отнять 5 очков")
#     if enter == "+":
#         print("+10 баллов")
#         score = score + 10
#         print("Твой счёт", score)
#
#     elif enter == "-":
#         print("-5 баллов")
#         score = score - 5
#         print("Твой счёт", score)
#
#     elif enter == "стоп":
#         print("Твой финальный счет: " , score)
#         break
#
#     else: print("неверный ввод")


# balance = 1000
# enter = 0
# while enter < balance:
#     enter = int(input("Введите сумму"))
#     if enter > balance:
#         print("Недостаточно средств")
#
#
#     elif enter <= balance:
#         balance = balance - enter
#         print("Средства списаны")
#         print("Остаток: ", balance)
#
#     elif enter == "выход":
#         break
# #
#     else:
#         print("неверный ввод")


# fuel = 100
# enter = 0
# while fuel > 0:
#     enter = int(input("сколько потратить топлива на поездку?"))
#     if enter < 0:
#         print("нельзя ввести отрицательно число")
#
#     elif enter > fuel:
#         print("Тебе не хватит топлива на эту поездку, выбирай другую")
#
#     else:
#         fuel = fuel - enter
#         print("Приехали, топлива осталось:", fuel)


# enter = 0
# usd = 100
#
# while usd > 0:
#     try:
#         enter = int(input("Введите кол-во долларов"))
#     except ValueError:
#         print("Ошибка! введите число ")
#         continue
#     if enter < 0:
#         print("нельзя отрицательное число")
#     elif enter == 0:
#         print("обмен окончен")
#         break
#
#     elif usd >= enter:
#         usd = usd - enter
#         print( f"Обменяно {enter}$, получено {enter * 41}грн. Остаток: {usd}$")
#     else:
#         print("неверный ввод")


# enter = 0
# try:
#     enter = int(input("Введи число"))
# except ValueError:
#     print("Это не число")
# else:
#     print( f"Ты ввел {enter}")
# finally:
#     print("попытка ввода завершена")


# enter = 0
# while True:
#     try:
#         enter = int(input("Введите свой возраст"))
#     except ValueError:
#         print("Это не число, попробуй снова")
#
#     else:
#         if enter <= 120 and enter >= 0:
#             print(f"Возраст принят: {enter}")
#             break
#         else:
#             print("Некорректный ввод")
#     finally:
#         print("Запрос обработан")


# result = 0
# enter1 = 1
# enter = 2
# while True:
#     try:
#         enter = int(input("Введи первое число"))
#         enter1 = int(input("Введи второе число"))
#         result = enter / enter1
#     except ValueError:
#         print("Нужно ввести число")
#         continue
#     except ZeroDivisionError:
#         print("Деление на 0 запрещено")
#         continue
#
#     else:
#         print(result)
#         break
#
#     finally: print("Попытка завершена")


# enter = 0
# items = ["яблоко", "банан", "груша"]
# while True:
#     try:
#         enter = int(input("Введите номер"))
#         print(f"Ты выбрал: {items[enter]}")
#         break
#     except ValueError:
#         print("Нужно ввести число")
#         continue
#     except IndexError:
#         print("Такого номера нет в списке")
#         continue
#
#     finally:
#         print("Попытка завершена")


# oper = 3
# res = 2
# enter1 = 0
# enter = 1
# while True:
#     try:
#         enter = int(input("Введи первое число"))
#         enter1 = int(input("Введи второе число"))
#         oper = input("Ввиде операцию")
#         if oper == "+":
#             res = enter + enter1
#         elif oper == "-":
#             res = enter - enter1
#         elif oper == "/":
#             res = enter / enter1
#         elif oper == "*":
#             res = enter * enter1
#     except ValueError:
#         print("Введи корректное число")
#     except ZeroDivisionError:
#         print("На ноль делить нельзя")
#     else:
#         print("Твой ответ: ", res)
#         break
#     finally:
#         print("Попытка завершена")


# total = 1
# for enter in range(1, 6):
#     total = total * enter
#     print(total)


# count = 0
# for i in range(1, 101):
#     if i % 7 == 0:
#         count = count + 1
# print(count)


# total = 1
# count = 0
#
# for total in range(15, 26):
#
#     print(f"{total} + ")


# words = ["apple", "banana", "kiwi", "strawberry", "fig"]
# for word in words:
#     if len(word) >= 4:
#         print(word)


# number = 1
#
# for i in range(15, 26):
#     print(f"{i} - это {number}-e число")
#     number = number + 1


# total = 0
# number = 1
# for i in range(10, 51, 5):
#     if number == 1:
#         print("Начало")
#         number = number + 1
#     else:
#         if i > total:
#             print(f"{i} больше чем {total}")
#
#         else:
#             print("Меньше")
#
#
#     total = i


# number = 0
# number1 = 0
# total = 0
# for total in range(1, 31):
#     if total % 2 == 0:
#         number = number + 1
#
#     elif total % 2 != 0:
#         number1 = number1 + 1
#
# print(f" четных {number}, нечетных {number1}")


# total = 0
# for i in range(1, 16):
#     total = i ** 2
#     print(f"Число {i}, Квадрат: {total}")


# for i in range(1, 51):
#     if i % 3 == 0 and i % 5 == 0:
#         print(i)


# total = 0
# for i in range(1, 101):
#
#     if i % 3 != 0:
#         total = total + i
# print(total)


# total = 0
# for i in range(1, 201):
#
#     if i % 4 == 0 and i % 6 == 0:
#         total = total + i
#
# print(total)


# count = 0
# for i in range(1, 151):
#     if i % 9 == 0 or i % 11 == 0:
#         count = count + 1
#
# print(count)


# numb = 0
# total = 0
# for i in range(1, 21):
#     if i % 2 == 0:                 # здесь у меня происходит сравнение i которое каждый шаг цикла обновляет
#         total = i ** 2             # при соблюдение условие 0 остатка при деление у меня последний i воздводится в квадрат и это записывается в сумму total которая выводится на экран
#         numb = total + numb
# print(numb)


# count = 0
# for i in range(1, 101):
#     if i % 3 != 0 and i % 4 != 0:
#         count = count + 1
# print(count)


# for i in range(1, 51):
#     if i % 17 == 0:
#         break
#     print(i)


# for i in range(1, 31):
#     if i % 4 == 0:
#         continue
#     print(i)


# for i in range(1, 4):
#     for j in range(1, 4):
#         print(f" i={i}, j={j}")


# total = 0
# for i in range(1, 6):
#     for j in range(1,6):
#         total = i * j
#         print(f"{i} x {j} = {total}")


# numb = "1"
# total = "*"
# for i in range(1, 6):
#
#     for j in range(1, i + 1):
#         print("*", end="")
#     print()


# for i in range(1, 6):
#     for j in range(1, 7 - i):
#         print("*", end="")
#     print()


# total = 0
# for i in range(1, 11):
#     for j in range(1,11):
#         if j % 2 == 0 and i % 2 ==0:
#             total = total + 1
# print(total)


# total = 0
# for i in range(1, 21):
#     for j in range(1, 21):
#         if i + j == 25:
#             print(f"{i} + {j} = 25")


# count = 0
# total = 0
# numb = 0
# for i in range(1,6 ):
#     for j in range(1,6):
#         if i != j:
#             count = i * j
#             total = count + total
# print(total)


# found = False
# total = 0
# for i in range(1, 11):
#
#     for j in range(1, 11):
#         total = i * j
#         if i * j > 50:
#             found = True
#             print(f"найдено i={i} j={j}, произведение {total}")
#             break
#     if found:
#         break


# total = 0
# for i in range(2, 31):
#     found = False
#     for j in range(2, i):
#         if i % j == 0:
#             found = True
#     if found != True:
#         print(i)


# reserved = 0
# text = 0
# for i in range(2, 201):
#     found = False
#     text = str(i)
#     reserved = text[::-1]
#     if text == reserved:
#         for j in range(2, i):
#
#             if i % j == 0:
#                 found = True
#         if found != True:
#             print(i)


# for i in range(1, 201):
#     text = str(i)
#     reserved = text[::-1]
#     if text == reserved:
#         print(text)


# fav_fruits = ["apple", "banana", "kiwi", "melon"]
# for fruit in fav_fruits:
#     print(fruit)


# total = 0
# total_numb = [7, 5, 2, 3, 6]
# for research in total_numb:
#     total = total + research
# print(total)


# words = ["часы", "тетрадь", "телефон", "наушники", 'разум']
# for i in range(len(words)):
#     print(f"Индекс {i}: {words[i]}")


# total = 0
# numb_list = []
# for i in range(1,11):
#     numb_list.append(i ** 2)
# print(numb_list)


# new_list = []
# numbers = [4, 12, 7, 25, 3, 18, 9, 30]
# for item in numbers:
#     if item > 10:
#         new_list.append(item)
# print(new_list)


# numbers = [4, 12, 7, 25, 3, 18, 9, 30]
# max_num = numbers[0]
# min_num = numbers[0]
# for item in numbers:
#     if max_num < item:
#         max_num = item
#     if min_num > item:
#         min_num = item
# print(max_num, min_num)


# numbers = [5, 10, 15, 20, 25, 30, 35, 40]
# print(numbers[:3])
# print(numbers[-3:])
# print(numbers[2:5])
# print(numbers[::-1])


# total = 0
# scores = [45, 78, 92, 63, 88, 34, 95, 71]
# last_four = scores[-4:]
# for item in last_four:
#     total = total + item
# total = total / len(last_foud)
# print(total)


# words = ["кот", "собака", "утка", "привет", 'пока']
# for item in range(len(words)):
#     print(item, words[item])


# numb = 0
# total = 0
# scores = [45, 78, 92, 63, 88, 34, 95, 71]
# last_four = scores[-4:]
# for index in range(len(last_four)):
#     total = total + last_four[index]
# numb = total / len(last_four)
# print(numb)


# names = ["Anna", "Max", "Oleg", "Kate", "Ivan", "Olga", "Dmitry"]
# new = []
# for i in names:
#     if i.startswith("O"):
#         new.append(i)
# print(new)


# count = 0
# numb = 0
# total = 0
# data = [23, 45, 12, 67, 34, 89, 15, 50]
# for i in data:
#     total = total + i
# numb = total / len(data)
# for j in data:
#     if j > numb:
#         count = count + 1
# print(count)


# words = ["python", "list", "loop", "data", "code"]
# new = []
# for i in words:
#     new.append(i.upper())
# print(new)

# aboutme = {"name": "Danil","age": "18", "city": "Kiev", "fav": "python"}
# for key, value in aboutme.items():
#     print(f"{key}: {value}")


# katalog = {"Хлеб": "20грн", "Курица": "100грн", "Яйца": "70грн"}
# for key, value in katalog.items():
#     print(f"{key} стоит {value}")


# stock = {"яблоки": 15, "бананы": 0, "апельсины": 8, "груши": 0, "виноград": 20}
# for key, value in stock.items():
#     if value == 0:
#         print(f"Товар: {key}, Остаток {value}")


# total = 0
# stock = {"яблоки": 15, "бананы": 0, "апельсины": 8, "груши": 0, "виноград": 20}
# for key, value in stock.items():
#     total = total + value
# print(total)


# total = 0
# max_num = 0
# min_num = 0
# grades = {"математика": 85, "физика": 92, "химия": 67, "биология": 78, "история": 55}
# for key, value in grades.items():
#     max_num = max_num + value
# total = max_num / len(grades)
# for key1, value1 in grades.items():
#     if value1 > total:
#         print(f"{key1}, {value1}")


# lesson = "математика"
# max_num = 85
# grades = {"математика": 85, "физика": 92, "химия": 67, "биология": 78, "история": 55}
# for key, value in grades.items():
#     if value > max_num:
#         max_num = value
#         lesson = key
# print(f"{lesson} {max_num}")


# min_price = 25
# product_min = "хлеб"
# prices = {"хлеб": 25, "молоко": 40, "сыр": 150, "яйца": 15, "масло": 90}
# for key, value in prices.items():
#     if value < min_price:
#         product_min = key
#         min_price = value
# print(f"{product_min} {min_price}")


# max = ""
# min = ""
# max_visits = 340
# min_visits = 340
# visits = {"понедельник": 340, "вторник": 210, "среда": 580, "четверг": 190, "пятница": 620}
# for key, value in visits.items():
#     if value > max_visits:
#         max_visits = value
#         max = key
#     if value < min_visits:
#         min_visits = value
#         min = key
# print(f"{max}:{max_visits} {min}: {min_visits}")


# count = 0
# sotrudnik = ""
# max_sal = 45000
# salaries = {"Иван": 45000, "Мария": 62000, "Пётр": 38000, "Анна": 71000, "Олег": 55000}
# for key, value in salaries.items():
#     if value > max_sal:
#         max_sal = value
#         sotrudnik = key
#     if value >= 50000:
#         count = count + 1
# print(f"{sotrudnik}: {max_sal}")
# print(f"Количетсво сотдруников с зп выше 50000: {count}")


# student = ""
# grades = {"Иван": 85, "Мария": 45, "Пётр": 92, "Анна": 38, "Олег": 67}
# first_key = next(iter(grades))
# min_point = grades[first_key]
# min_grades = []
# for key, value in grades.items():
#     if value < min_point:
#         min_point = value
#         student = key
#     if value < 60:
#         min.append(key)
# print(min_grades)
# print(f"Самая низкая оценка у студента: {student} ({min_point})")


# print(max([4, 15, 2, 8]))


# grades = {"Иван": 85, "Мария": 45, "Пётр": 92, "Анна": 38, "Олег": 67}
# print(max(grades.values()))


# count = 0
# scores = [45, 92, 38, 67, 85, 12, 99, 58, 73, 29, 15]
# scores1 = scores[:3]
# scores2= scores[-3:]
# total = len(scores)
# for i in scores:
#     if i < 60:
#         count = count + 1
# print(scores1, scores2)
# print(count)
# print(f"Провалили тест: {count} из {total} студентов")


# scores = [45, 92, 38, 67, 85, 12, 99, 58, 73, 29]
# scores.append(88)
# scores.sort()
# scores.remove(12)
# print(scores)
# total = scores[-1]
# print(total)


# count = 0
# average = 0
# sales = [1200, 950, 1800, 700, 2100, 1600, 890]
# max_sal = max(sales)
# total = sum(sales)
# sales1 = sales[:3]
# sales2 = sales[-3:]
# average = total / len(sales)
# for j in sales:
#     if j > average:
#         count = count + 1
# print(f"Средняя продажа: {average}")
# print(f"Дней выше среднего: {count} из 7")


# sum = ""
# words = ""
# sentence = " Python — отличный язык для Бэкенда "
# sentence = sentence.strip()
# sentence = sentence.lower()
# words = sentence.split( )
# sum = len(words)
# print(words)
# print(f"Обработанный текст: {sentence}")
# print(f"Количество слов: {sum}")


# words1 = ""
# words = ""
# raw_data = "Иван:85,Мария:45,Пётр:92,Анна:38,Олег:67"
# raw1 = ""
# words = raw_data.split(",")
# grades = {}
# for i in words:
#     words1 = i.split(":")
#     grades[words1[0]] = int(words1[1])
# print(grades)


# spisok = []
# sum1 = 0
# min_amount = 1000
# orders = [
#     {"customer": "Иван", "amount": 1200},
#     {"customer": "Мария", "amount": 3400},
#     {"customer": "Пётр", "amount": 800},
#     {"customer": "Анна", "amount": 5600},
#     {"customer": "Олег", "amount": 450}
# ]
# max_sum = orders[0]["amount"]
# for order in orders:
#     sum1 = sum1 + order["amount"]
#     if order["amount"] > min_amount:
#         spisok.append(order["customer"])
#     if order["amount"] > max_sum:
#         max_sum = order["amount"]
#     print(f"{order["customer"]} - {order["amount"]}")
# print(f"Максимальная сума {max_sum}")
# print(f"Сума всех заказов {sum1}")
# print(spisok)


# part = ""
# slovar = {}
# items = []
# raw = "  Ноутбук:45000 , Мышь:800,Клавиатура:1500  , Монитор:12000 "
# raw = raw.strip()
# raw = raw.split(",")
# for i in raw:
#     i = i.strip()
#     part = i.split(":")
#     slovar[part[0]] = int(part[1])
# total = ""
# first = next(iter(slovar))
# max_point = slovar[first]
# for key, value in slovar.items():
#     if value >= max_point:
#         max_point = value
#         total = key
# print(slovar)
# print(f"{total}:{max_point}")


# slovo = "стоит"
# total = ""
# review = "   Отличный ТОВАР!!! Реально Стоит Своих Денег...   "
# review = review.strip()
# review = review.lower()
# total = review.count(slovo)
# review = review.split()
# print(review)
# print(f"Кол-во слов: {len(review)}")
# print(f"Слово:'{slovo}' встретилось столько раз: {total}")


# count1 = 0
# part0 = ""
# part1 = ""
# raw = {}
# raw_reviews = [
#     "  Ноутбук: Отлично работает, стоит своих денег!  ",
#     "мышь:ужасное качество, не стоит внимания",
#     "  Клавиатура:  Стоит купить, крутая вещь ",
#     "Монитор: обычный, ничего особенного"
# ]
# for i in raw_reviews:
#     i = i.strip()
#     part0 = i.split(":", 1)
#     part0[0] = part0[0].strip()
#     part0[1] = part0[1].strip()
#     part0[0] = part0[0].capitalize()
#     part0[1] = part0[1].lower()
#     raw[part0[0]] = part0[1]
# print(raw)
# for key,value in raw.items():
#     if "стоит" in value:
#         count1 = count1 + 1
# print(count1)


# invalidus = []
# validus = []
# total = ""
# part0 = ""
# raw_users = [
#     "  ivan_petrov@GMAIL.com  ",
#     "maria.k@Mail.ru",
#     "invalid-email",
#     "  oleg_sidorov@YANDEX.ru",
#     "anna@",
# ]
# for i in raw_users:
#     total = i.split("@")
#     if "@" in i and len(total[1]) > 1:
#         validus.append(i)
#
#     else:
#         invalidus.append(i)
# print(invalidus, validus)
# # for i in raw_users:
#     i = i.strip()
#     part0 = i.split("@")
#     part0[0] = part0[0].strip()
#     part0[1] = part0[1].strip()
#     print(part0)


# total = ""
# invalid = []
# valid = []
# raw_users = [
#     "  ivan_petrov@GMAIL.com  ",
#     "maria.k@Mail.ru",
#     "invalid-email",
#     "  oleg_sidorov@YANDEX.ru",
#     "anna@",
# ]
# for i in raw_users:
#     i = i.strip()
#     i = i.lower()
#     total = i.split("@")
#     if "@" in i and len(total[1]) > 0:
#         valid.append(i)
#     else:
#         invalid.append(i)
# print(f"Валидные:{valid}")
# print(f"Не валидные:{invalid}")
# print(f"Длинна валидных: {len(valid)}, длина не валидных: {len(invalid)}")


# text = "  ПРИВЕТ мир  "
# text = text.strip()
# print(text)
# text = text.lower()
# print(text)
# text = text.split()
# print(text)


# text = "  ПРИВЕТ мир  "
# text = text.split()
# new_text = []
# for word in text:
#     new_text.append(word.lower())
# print(new_text)


# total = 0
# part = ""
# data = "  ключ1:10, ключ2:20, ключ3:30  "
# data = data.strip()
# data = data.split(",")
# for part in data:
#
#     part = part.strip()
#     print(part)


# data = "яблоко:50, груша:30, банан:20"
# data = data.split(",")
# for part in data:
#     part = part.strip()
#     print(part)


# full = {}
# raw = "яблоко:50, груша:30, банан:20"
# raw = raw.split(",")
# for part in raw:
#     part = part.strip()
#     part = part.split(":")
#     full[part[0]] = int(part[1])
# print(full)


# totalname = []
# raw = {}
# raw_orders = "мария:3400, иван:1200, пётр:800, анна:5600, олег:450"
# raw_orders = raw_orders.split(",")
# part = ''
# for part in raw_orders:
#     part = part.strip()
#     part = part.split(":")
#     raw[part[0]] = int(part[1])
# count = 0
# total = {}
# for key,value in raw.items():
#     if value > 1000:
#         count = count + 1
#         totalname.append(key)
# print(raw)
# print(f"Заказов дороже 1000: {count}")
# print(f"Имена с заказами дороже 1000: {totalname}")


# total1 = 0
# raw1 = {}
# part1 = ""
# raw = ("иван:85-90, мария:45-60, "
#        "пётр:92-88, анна:38-40, олег:67-70")
# raw = raw.strip()
# raw = raw.split(",")
# scores = ''
# total = 0
# for part in raw:
#     part = part.strip()
#     part = part.split(":")
#     scores = part[1].split("-")
#     raw1[part[0]] = [int(scores[0]), int(scores[1])]
# for key,value in raw1.items():
#     total1 = sum(value)
#     total = total1 / len(value)
#     print(f"Имя: {key}, средний балл: {total}")


# count = 0
# total2 = 0   #для поиска среднего
# names = []
# total = 0 # средняя зп 46800
# raw1 = {} #проходной словарь
# raw = "иван:продажи:45000, мария:маркетинг:52000, пётр:продажи:38000, анна:it:67000, олег:маркетинг:41000"
# raw = raw.strip()
# raw = raw.split(",")
# for part in raw:
#     part = part.strip()
#     part = part.split(":")
#     raw1[part[0]] = {"отдел": part[1], "зарплата": int(part[2])}
# for key,value in raw1.items():
#     total = total + value["зарплата"]
# total2 = total / len(raw1)
# for key, value in raw1.items():
#     if value["зарплата"] > total2:
#         count = value["зарплата"]
#         names.append(count)
# for key,value in raw1.items():
#     print(f"{key} работает в {value["отдел"]}, зарплата: {value["зарплата"]}")
# print()
# print(f"Средняя зарплата всех сотрудников: {total2}")
# print(f"Сотрудники с зарплатой выше средней: {names}")


# books = {
#     "1984": {"author": "Оруэлл", "year": 1949, "pages": 328},
#     "Мастер и Маргарита": {"author": "Булгаков", "year": 1967, "pages": 480},
#     "Преступление и наказание": {"author": "Достоевский", "year": 1866, "pages": 671}
# }
# page = 0
# name = ""
# total = 0
# total = books["1984"]["pages"]
# count = 0
# for key, value in books.items():
#     print(f"{key} - {value["author"]}, {value["year"]} год, {value["pages"]} страниц")
#     if value["year"] < 1950:
#         count = count + 1
# for key,value in books.items():
#     if value["pages"] >= total:
#         name = key
#         page = value["pages"]
# print()
# print(f"Кол-во книг написанных до 1950 года: {count}")
# print()
# print(f"Название: {name}, страниц: {page}")


# mafter2000 = {}
# movies = {
#     "Начало": {"director": "Нолан", "year": 2010, "rating": 8.8, "genre": "фантастика"},
#     "Крёстный отец": {"director": "Коппола", "year": 1972, "rating": 9.2, "genre": "драма"},
#     "Матрица": {"director": "Вачовски", "year": 1999, "rating": 8.7, "genre": "фантастика"},
#     "Побег из Шоушенка": {"director": "Дарабонт", "year": 1994, "rating": 9.3, "genre": "драма"}
# }
# name = []
# name_movie = ""
# rate = 0
# total = movies["Начало"]["rating"]
# total_rate = 0
# max_rate = 0
# for key,value in movies.items():
#     print(f"{key} {value["year"]} - {value["director"]}, рейтинг {value["rating"]} жанр: {value["genre"]}")
#     if value["genre"] == "фантастика":
#         name.append(key)
#     elif value["rating"] >= rate:
#         rate = value["rating"]
#         name_movie = key
#         director = value["director"]
# for key, value in movies.items():
#         max_rate = max_rate + value["rating"]
# total_rate = max_rate / len(movies)
# for key, value in movies.items():
#     if value["year"] > 2000:
#         mafter2000[key] = value
# print()
# print(mafter2000)
# print()
# print(f"Средний рейтинг всех фильмов: {total_rate}")
# print()
# print(f"{name_movie} - {director}: {rate}")
# print()
# print(f"Фильмы с жанром фантастика: {name}")


# raw1 = []
# result = {}
# raw = "яблоко:20, груша:30, банан:50, слива:70"
# raw = raw.strip()
# raw = raw.split(",")
# for part in raw:
#     part = part.strip()
#     part = part.split(":")
#     result[part[0]] = int(part[1])
# first_key = next(iter(result))
# max_point = result[first_key]
# biggest_num = max_point
# biggest = []
# for key, value in result.items():
#     if max_point <= value:
#         max_point = value
# biggest.append(max_point)
# print(result)
# print(biggest)


# raw1 = {}
# total = 0
# raw = "пн:1200, вт:950, ср:1800, чт:700, пт:2100"
# raw = raw.strip()
# raw = raw.split(",")
# for part in raw:
#     part = part.strip()
#     part = part.split(":")
#     part[1] = int(part[1])
#     total = total + part[1]
#     raw1[part[0]] = part[1]
# average = 0
# sell = 0
# day = 0
# first = next(iter(raw1))
# max_point = raw1[first]
# for key,value in raw1.items():
#     if max_point < value:
#         max_point = value
#         day = key
# sell = max_point
#
# average = total / len(raw)
#
# print(average)
# print(day, sell)
# print(raw1)


# def square(number):
#     result = number * number
#     return result
#
# result = square(4)
# print(result)


# def add(a, b):
#     return a + b
# number = add(3, 5 )
# print(number)


# def calculate_total(price,quantity, discount=0):
#     result = price * quantity * (1 - discount / 100)
#     return result
# print(calculate_total(100, 3, 0))


# total = 0
# def average_scores(score):
#     total = sum(score)
#     count = len(score)
#     result = total / count
#     return result
# result = average_scores([50,40,80])
# print(result)


# def is_passed(score):
#      return score >= 60
#
#
# grade = []
# def passed_students(grades):
#      for key,value in grades.items():
#          if is_passed(value):
#              return value
# grades = {"иван": 85, "мария": 45, "пётр": 92, "анна": 38, "олег": 67}
# print(passed_students(grades))


# def square(x):
#     return x*x
# print(square(3))


# choice = None
# def is_even(n):
#      return n % 2 == 0
# print(is_even(11))


# equal_result = "Равенство"
# def max_of_two(a,b):
#      if a == b:
#          return equal_result
#      return max(a, b)
# num = max_of_two(10,15)
# print(num)


# def greet(name, greeting="Привет"):
#      return (f"{name}, {greeting}")
# print(greet("Аня","Здраствуй"))
# print(greet("Аня"))


# def bmi(weight, height):
#      return weight / height**2
# print(bmi(63,1.80))


# def factorial(n):
#      result = 1
#      for  i in range(1, n+ 1):
#          result = result * i
#      return result
# num = factorial(5)
# print(num)


# def count_vowels(text):
#     count = 0
#     gls = "аеёиоуыэюя"
#     for letter in text:
#         if letter in gls:
#             count = count + 1
#     return count
# num = count_vowels("Привет")
# print(num)


# def is_even(n):
#     return n % 2 == 0
# print(is_even(4))
# print(is_even(7))


# def count_evens(n):
#     count = 0
#     for part in n:
#         if is_even(part):
#             count += 1
#     return count
# print(count_evens([1, 2, 3, 4, 5, 6]))


# def is_adult(age):
#     return age >= 18

# def filter_adults(users):
#     result = []
#     for part in users:
#         if is_adult(part["age"]):
#             result.append(part)
#     return result

# def average_age(a):
#     total = 0
#     for part in a:
#         total = total + part['age']
#     return total / len(a)
# users = [
#     {"name": "Иван", "age": 25},
#     {"name": "Мария", "age": 17},
#     {"name": "Пётр", "age": 32},
#     {"name": "Анна", "age": 15},
#     {"name": "Олег", "age": 68}
# ]
# adults = filter_adults(users)
# print(adults)
# print(average_age(users))


# def is_expensive(price):
#     return price > 5000
# def total_price(prod):
#     total = 0
#     for part in prod:
#         total = total + part["price"]
#
#     return total
# def filter_expensive(prod):
#     exp = []
#     for part in prod:
#         if is_expensive(part["price"]):
#             exp.append(part)
#     return exp
# prod = [
#     {"name": "Ноутбук", "price": 45000},
#     {"name": "Мышь", "price": 800},
#     {"name": "Клавиатура", "price": 1500},
#     {"name": "Монитор", "price": 12000}
# ]
# p = filter_expensive(prod)
# print(total_price(prod))
# print(p)


# def is_valid_email(email):
#         if "@" in email:
#             part = email.split("@")
#             if len(part[1]) > 0:
#                 return True
#
# def count_invalid(user):
#     non = []
#     valid = []
#     for part in user:
#         if is_valid_email("email"):
#             non.append(part["name"])
#         elif is_valid_email(part["email"]) == False:
#             valid.append(part["name"])
#     return valid
#
# def get_valid_users(user):
#     mus = 0
#     total = 0
#     example = []
#     for part in user:
#         total += 1
#         if is_valid_email(part["email"]):
#             mus += 1
#             example.append(part["name"])
#     return example, total - mus
#
# users = [
#     {"name": "Иван", "email": "ivan@mail.com"},
#     {"name": "Мария", "email": "invalid-email"},
#     {"name": "Пётр", "email": "petr@gmail.com"},
#     {"name": "Анна", "email": "anna@"}
# ]
# full = is_valid_email(users)
# print(get_valid_users(users))
# print(full)


# CLASSES


# class Cat:
#     legs = 4
#     def __init__(self, name, color):
#         self.name = name
#         self.color = color
#     def meow(self):
#         return f"Это {self.name}, цвет - ({self.color}), он говорит: Мяу!, у него {self.legs} лапы"
#
#
# cat1 = Cat("Барсик", "рыжий")
# cat2 = Cat("Мурка", "черный")
# print(cat1.meow())
# print(cat2.meow())


# class Animal:
#     def __init__(self, name):
#         self.name = name
#
#     def introduce(self):
#         return f"я {self.name}"
#
# class Cat(Animal):
#     def meow(self):
#         return f"{self.name} говорит: Мяу! "
#
# class Dog(Animal):
#     def bark(self):
#         return f"{self.name} говорит: Гав!"


# class Animal:
#     def __init__(self, name):
#         self.name = name
#     def introduce(self):
#         return f"{self.name}"
#
# class Bird(Animal):
#     def fly(self):
#         return f"{self.name} умеет летать "
#
# bird1 = Bird("Кеша")
# print(bird1.introduce())
# print(bird1.fly())


# class Animal:
#     def __init__(self, name):
#         self.name = name
#     def introduce(self):
#         return f"{self.name}"
#
# class Bird(Animal):
#     def __init__(self,name,can_fly):
#         super().__init__(name)
#         self.can_fly = can_fly
#
#     def fly(self):
#         if self.can_fly:
#             return f"{self.name} умеет летать"
#         else:
#             return f"{self.name} не умеет летать"
#
# bird1 = Bird("Кеша",True)
# bird2 = Bird("Страус", False)
# print(bird1.introduce())
# print(bird1.fly())
# print(bird2.introduce())
# print(bird2.fly())


# class User:
#     def __init__(self,username,email):
#         self.username = username
#         self.email = email
#
#     def get_info(self):
#         return f"{self.username} {self.email}"
#
# class Admin_user(User):
#     def __init__(self,access,username,email):
#         super().__init__(username,email)
#         self.access = access
#
#     def get_info(self):
#         base = super().get_info()
#         return f"{base}, уровень доступа {self.access}"
# us = Admin_user(3, "Аня", "anya@mail.com")
# print(us.get_info())


# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#     def get_info(self):
#         return f"{self.name} стоит {self.price} грн."
#
# class Discount(Product):
#     def __init__(self, name, price,discount):
#         super().__init__(name, price)
#         self.discount = discount
#     def get_info(self):
#         base = super().get_info()
#         final_price = (self.price) - self.price * self.discount / 100
#         return f"{base} скидка {self.discount}% = {final_price}"
#
# p1 = Discount("Наушники", 3000, 20)
# print(p1.get_info())


# class Employee:
#     def __init__(self,name, salary):
#         self.name = name
#         self.salary = salary
#     def get_info(self):
#         return f"У {self.name} зарплата: {self.salary} грн."
#
# class Manager(Employee):
#     def __init__(self, name, salary, bonus):
#         super().__init__(name,salary)
#         self.bonus = bonus
#     def get_info(self):
#         base = super().get_info()
#         final = self.salary + (self.salary * self.bonus / 100)
#         return f"{base}, бонус {self.bonus}%, итого: {final} "
#
# m1 = Manager("Игорь", 60000, 10)
# print(m1.get_info())


# class Vehicle:
#     def __init__(self,brand, speed):
#         self.brand = brand
#         self.speed = speed
#     def get_info(self):
#         return f"{self.brand} скорость {self.speed} км/ч"
#
# class Car(Vehicle):
#     def __init__(self, brand,speed,fuel):
#         super().__init__(brand,speed)
#         self.fuel = fuel
#     def get_info(self):
#         info = super().get_info()
#         return f"{info}, топливо: {self.fuel}"
#
# class SportsCar(Car):
#     def __init__(self, brand, speed, fuel, boost):
#         super().__init__(brand,speed,fuel)
#         self.boost = boost
#     def get_info(self):
#         base = super().get_info()
#         final = self.speed + self.boost
#         return f"{base}, дополнительная макс скорость + {self.boost}, макс. скорость {final}"
#
# sc = SportsCar("Ferrari", 250, "бензин", 100)
# print(sc.get_info())


# class Person:
#     def __init__(self, name,age):
#         self.name = name
#         self.age = age
#     def introduce(self):
#         return f"я {self.name} мне {self.age} лет"
#
# class Teacher(Person):
#     def info(self):
#         return f"{self.name} {self.age}, он/она учит "
#
# class Doctor(Person):
#     def info(self):
#         return f"{self.name} {self.age} он/она лечит"
#
# class Student(Person):
#     def info(self):
#         return f"{self.name} {self.age} он/она учится"
#
# person = Teacher("Андрей",41)
# person1 = Doctor("Анна",26)
# pers2 = Student("Максим",19)
# print(person.introduce())
# print(person1.introduce())
# print(pers2.introduce())


# class Building:
#     def __init__(self, address, floor):
#         self.address = address
#         self.floor = floor
#
#     def describe(self):
#         return f"Здание по адресу: {self.address}, кол-во этажей: {self.floor} "
#
# class Hospital(Building):
#     def healthy(self):
#         return f"На {self.address}, Больница "
#
# class School(Building):
#     def teach(self):
#         return f"На {self.address}, школа в которой учат детей"
#
# class Mall(Building):
#     def funy(self):
#         return f"На {self.address}, там развлекаются "
# h = Hospital("Пушкина 9", 2)
# s = School("Победы 2", 4)
# m = Mall("Сосновая 23", 3)
# print(h.describe())
# print(h.healthy())
# print()
# print(s.describe())
# print(s.teach())
# print()
# print(m.describe())
# print(m.funy())

# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
#         self.is_borrowed = False
#
# class Library:
#     def __init__(self,book):
#         self.books = ["Война и мир"]
#     def add_book(self,book):
#         self.books.append(book)
#     def borrow_book(self, title):
#         for book in self.books:
#             if book.title == title and book.is_borrowed == False:
#                 book.is_borrowed = True
#                 return f"Вы взяли книгу {title}"
#             return f"Книга {title} недоступна"
#     def list_available(self):
#         result = []
#         for book in self.books:
#             if book.is_borrowed == False:
#                 result.append(book.title)
#         return result
#
# b1 = Book("Война и мир", "Толстой")
# print(b1.is_borrowed)


# class Engine:
#     def start(self):
#         return "Двигатель запущен"
#
# class Car:
#     def __init__(self,engine):
#         self.engine = engine
#
#     def drive(self):
#         result = self.engine.start()
#         return f"{result} + машина едет"
#
# engine = Engine()
# car = Car(engine)
# print(car.drive())   # → "Двигатель запущен. Машина едет."


# numb = []
# for part in range(0,21):
#     if part % 2 == 0:
#         numb.append(part)
# print(numb)


# class Dog:
#     def __init__(self,name):
#         self.name = name
#
#     def bark(self):
#         return "гав-гав"
# dog = Dog("Рекс")
# print(dog.bark())


# class CoPilot:
#     def __init__(self, fuel, meters):
#         self.fuel = fuel
#         self.meters = meters
#         self.altitude = 0
#         fuels = 0
#         self.test = 0
#     def climb(self,meters):
#         fuels = meters / 100
#         if fuels > self.fuel:
#             return "Топливо не достаточно"
#         self.fuel -= fuels
#         self.altitude += meters
#
#         return f"Высота - {self.altitude}"
#
#     def status(self):
#         return f"Высота - {self.altitude}, остаток топлива - {self.fuel}"
#
# pilot = CoPilot(5, 100)
# print(pilot.climb(500))
# print(pilot.status())


# meters = 100
# meterss = meters[:1][-1:]
# print(round(meterss, 0))


#
# class Solution:
#     def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
#         streak = 0
#         count =  0
#
#         for numb in nums:
#             if nums[count] == numb:
#                 count += 1
#                 streak += 1
#             else:
#                 count = 0
#
#         return streak
#
#


nums = [4, 3, 2, 7, 8, 2, 3, 1]
print(nums[0])
