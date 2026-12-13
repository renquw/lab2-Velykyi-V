# Лабораторна робота №2. Створення та використання функцій, реалізація рекурсії
# Варіант: 3 (впишіть свій варіант)
# ПІБ: Великий Владислав Сергійович (впишіть своє ПІБ)

# Тут має бути Ваш код
from datetime import datetime, timedelta
import random
from typing import List, Callable, Dict

# 1. Звичайна функція (калорії)
def calculator_calories(minutes: float) -> float:
    # 10 калорій за хвилину бігу
    calories_burnet = minutes * 10
    return calories_burnet

# 2. Звичайна функція (вода)
def calculator_water(kg: float) -> float:
    # 30 мл води на 1 кг ваги
    daily_water_intake = kg * 0.03
    return daily_water_intake

# 3. Функція з параметром за замовчуванням
def calculator_target_heart_rate(max_hr: int, zone: str = 'fat_burn') -> float:
    # Розрахунок пульсу для тренувальної зони
    if zone == 'cardio':
        return max_hr * 0.8
    return max_hr * 0.65

# 4. Функція зі змінною кількістю аргументів (*args) — ДОДАНО!
def total_workout_duration(*sessions: float) -> float:
    """Обчислює загальний час кількох тренувань."""
    return sum(sessions)

# 5. Рекурсивна функція (прогресивне перевантаження)
def calculator_progressive_overload(start_weight: float, increment: float, weeks: int) -> float:
    # Розрахунок робочої ваги через задану кількість тижнів
    if weeks <= 1:
        return start_weight
    return increment + calculator_progressive_overload(start_weight, increment, weeks - 1) 

# 6. Лямбда-функція
kg_to_lbs = lambda kg: kg * 2.20462

# 7. Генерація тестових даних (створюємо список із 20+ словників-тренувань)
def generate_workout_data(days: int) -> List[Dict[str, float]]:
    base_date = datetime(2026, 1, 1)
    exercises = ['running', 'workout', 'volleyball']
    data = []
    
    for i in range(days):
        current_date = base_date + timedelta(days=i)
        data.append({
            'date': current_date.strftime('%Y-%m-%d'),
            'exercise': random.choice(exercises),
            'duration': round(random.uniform(30, 90), 1),  # хвилини
            'calories': round(random.uniform(200, 700), 1)  # ккал
        })
    return data

# 8. Функція вищого порядку
def apply_to_workout_data(data: List[Dict[str, float]], func: Callable[[float], float]) -> List[Dict[str, float]]:  
    updated_data = []
    for item in data:
        new_item = item.copy()
        new_item['calories'] = func(new_item['calories'])
        updated_data.append(new_item)
        
    return updated_data

def main():
    print("Вітаємо у фітнес-калькуляторі та трекері навантажень!")
    
    # Генеруємо набір даних (25 елементів)
    workout_data = generate_workout_data(25)

    while True:
        print("\n--- МЕНЮ ОПЕРАЦІЙ ---")
        print("1. Показати перші 5 записів тренувань")
        print("2. Розрахувати цільовий пульс (з параметром за замовчуванням)")
        print("3. Обчислити загальний час тренувань (*args)")
        print("4. Конвертувати вагу в кілограмах у фунти (лямбда)")
        print("5. Розрахувати прогресивне перевантаження (рекурсія)")
        print("6. Збільшити калорії на 10% (функція вищого порядку)")
        print("7. Вийти з програми")
        
        try:
            choice = int(input("Ваш вибір (1-7): "))
            
            if choice == 1:
                print("\nІсторія тренувань (перші 5):")
                for item in workout_data[:5]:
                    print(f"Дата: {item['date']}, Вправа: {item['exercise']}, "
                          f"Час: {item['duration']} хв, Калорії: {item['calories']} ккал")
                          
            elif choice == 2:
                hr = int(input("Введіть ваш максимальний пульс: "))
                target = calculator_target_heart_rate(hr)
                print(f"Рекомендована цільова зона пульсу: {target:.1f} уд/хв")
                
            elif choice == 3:
                print(f"Загальний час трьох тренувань (45, 60, 30 хв): {total_workout_duration(45, 60, 30)} хв")
                
            elif choice == 4:
                kg = float(input("Введіть вагу в кг: "))
                print(f"Вага у фунтах: {kg_to_lbs(kg):.2f} lbs")
                
            elif choice == 5:
                start = float(input("Початкова вага (кг): "))
                inc = float(input("Збільшення за тиждень (кг): "))
                wks = int(input("Кількість тижнів: "))
                final_w = calculator_progressive_overload(start, inc, wks)
                print(f"Розрахована робоча вага через {wks} тижнів: {final_w:.1f} кг")
                
            elif choice == 6:
                boosted = apply_to_workout_data(workout_data[:3], lambda c: c * 1.1)
                print("\nКалорії після застосування функції вищого порядку (+10%):")
                for item in boosted:
                    print(f"Дата: {item['date']}, Оновлені калорії: {item['calories']:.1f} ккал")
                    
            elif choice == 7:
                print("Дякуємо за використання програми!")
                break
            else:
                print("Невірний вибір. Будь ласка, оберіть число від 1 до 7.")
                
        except ValueError:
            print("Помилка: введіть ціле число для вибору пункту меню або числове значення для розрахунків.")

if __name__ == "__main__":
    main()


# Не забувайте форматувати вивід та додавати коментарі!
