# Завдання 1
# Є список з іменами. Видаліть лишні пробіли і
# переведіть їх у формат “Прізвище Ім’я”
# Дивись сюди

# bad_names = [
#     " іванов пЕТРО",
#     "сидорЕНКО марія ",
#     " Коваленко    АНДРІЙ",
#     " мИХАЙЛЕНКО оЛЕНА   ",
# ]
#
# # має бути
# corrected_names = [
#     "Іванов Петро",
#     "Сидоренко Марія",
#     "Коваленко Андрій",
#     "Михайленко Олена",
# ]
#
# for i in range(len(bad_names)):
#     bad_names[i] = " ".join(bad_names[i].split()).title()
#
# corrected_names = bad_names
#
# print(corrected_names)

# Завдання 2
# Є список який потенційно містить номери
# банківських карток. Для кожного елемента списку:
# ● видаліть усі пробіли та дефіси
# ● якщо рядок складається не з цифр або містить не 16
# символів – видаліть
# ● створіть новий список куди добавте замасковані
# номери(лишаєте лише перші та останні 4 цифри а
# решту замінити на *, приклад 1234********7896
# Дивись сюди

bad_passwords = [
    "1234 5678 9012 3456",  # ОК
    " 4444-3333-2222-1111",  # OK
    "abcd efgh ijkl mnop",  # wrong
    "000011112222333",  # wrong(15 цифр)
    "9999-8888-7777-6666",  # OK
    "1111 2222 3333 4444 extra",  # wrong(є літери)
    "5555-6666-7777-8888",  # OK
]

# результат
hidden_passwords = []

for i in range(len(bad_passwords)):
    bad_passwords[i] = bad_passwords[i].replace("-", "")
    bad_passwords[i] = bad_passwords[i].replace(" ", "")

for i in range(len(bad_passwords)):
    if bad_passwords[i].isdigit() and len(bad_passwords[i]) == 16:
        hidden = bad_passwords[i][:4] + "********" + bad_passwords[i][-4:]

        hidden_passwords.append(hidden)

print(hidden_passwords)

#
