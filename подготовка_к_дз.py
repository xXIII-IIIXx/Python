# Играем с переменными
my_heigh = 168
print(my_heigh)

my_name = "Анна"
my_name = "Анна Котова"
print(my_name)

pet_name = input("Допиши имя питомца: ")
print("Ваш любимчик - " + pet_name)



#Играем с функциями
def print_python():       #объявляем
    print("Учу Python!")  # что делает ф-я

print_python()            # вязываем ф-ю

# 5) Параметризация функций
def print_letter(let):
    print(let, end='')


print_letter('C')
print_letter('т')
print_letter('у')
print_letter('д')
print_letter('е')
print_letter('н')
print_letter('т')