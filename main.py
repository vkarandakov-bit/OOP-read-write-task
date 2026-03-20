from pprint import pprint

def get_shop_list_by_dishes(dishes, person_count):
    summary_ingredients = {}

    for dish in dishes:
        if dish in cook_book:
            for ingredient in cook_book[dish]:
                ingredient_name = ingredient['ingredient_name']
                total_quantity = ingredient['quantity'] * person_count

                if ingredient_name in summary_ingredients:
                    summary_ingredients[ingredient_name]['quantity'] += total_quantity
                else:
                    summary_ingredients[ingredient_name] = {
                        'measure': ingredient['measure'],
                        'quantity': total_quantity
                    }
        else:
            print('Блюдо не найдено')
    return summary_ingredients



cook_book = {}

with open('recipes.txt', 'r', encoding='utf-8') as f:
    for line in f:
        dish_name = line.strip()
        if not dish_name:
            continue

        ingredient_count = int(f.readline().strip())
        ingredients = []

        for i in range(ingredient_count):
            name, quantity, measure = f.readline().strip().split(' | ')
            ingredients.append({
                'ingredient_name': name,
                'quantity': int(quantity),
                'measure': measure
            })

        cook_book[dish_name] = ingredients

# Ответ на задачу 1 - отображаем искомый словарь

print('Ответ по задаче 1 - искомый словарь:')
pprint(cook_book, sort_dicts=False)

# Ответ на задачу 2 - словарь с названием ингредиентов и его количества для блюда
print('\nОтвет на задачу 2 - словарь с названием ингредиентов и их количества\n')
pprint(get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2))
print('\nВариант со сложением ингридентов - Яичница, Омлет\n')
pprint(get_shop_list_by_dishes(['Яичница', 'Омлет'], 2))

## Задача 3

file_names = ['1.txt', '2.txt', '3.txt']
files_data = []

for name in file_names:
    with open(name, 'r', encoding='utf-8') as f:
        file_text = f.readlines()
    files_data.append((len(file_text), name, file_text))

files_data.sort()

with open('result.txt', 'w', encoding='utf-8') as out_f:
    for count, name, file_text in files_data:
        out_f.write(f'{name}\n')
        out_f.write(f'{count}\n')
        out_f.writelines(file_text)



