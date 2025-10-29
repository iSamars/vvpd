from color_utils import lighten, darken


def display_color_change(original_color, new_color, operation, percent):
    """Отображает изменение цвета в наглядном виде"""
    print(f"\n{'═' * 60}")
    print(f"ОРИГИНАЛЬНЫЙ ЦВЕТ: {original_color}")
    print(f"{operation.upper()} НА {percent}%: {new_color}")
    print(f"{'═' * 60}")
    
    # Визуальное представление цветов
    block_size = 20
    original_block = f"\033[48;2;{int(original_color[1:3], 16)};{int(original_color[3:5], 16)};{int(original_color[5:7], 16)}m{' ' * block_size}\033[0m"
    new_block = f"\033[48;2;{int(new_color[1:3], 16)};{int(new_color[3:5], 16)};{int(new_color[5:7], 16)}m{' ' * block_size}\033[0m"
    
    print(f"Визуализация: {original_block} → {new_block}")
    print(f"{'═' * 60}")


def get_valid_color():
    """Получает валидный цвет от пользователя"""
    while True:
        color = input("Введите цвет в формате #RRGGBB (например, #FF0000): ").strip().upper()
        
        if color == "BACK":
            return None
            
        if not color.startswith('#'):
            print("Ошибка: Цвет должен начинаться с символа #")
            continue
            
        if len(color) != 7:
            print("Ошибка: Цвет должен содержать 6 символов после #")
            continue
            
        try:
            # Проверяем, что все символы - валидные hex-значения
            int(color[1:], 16)
            return color
        except ValueError:
            print("Ошибка: Некорректный hex-формат цвета")


def get_valid_percent(operation):
    """Получает валидный процент от пользователя"""
    while True:
        try:
            percent_input = input(f"Введите процент для {operation} (0-100) или 'back' для возврата: ").strip()
            
            if percent_input.upper() == "BACK":
                return None
                
            percent = int(percent_input)
            
            if 0 <= percent <= 100:
                return percent
            else:
                print("Ошибка: Процент должен быть в диапазоне от 0 до 100")
                
        except ValueError:
            print("Ошибка: Введите целое число от 0 до 100")


def lighten_interactive():
    """Интерактивное осветление цвета"""
    print("\nОСВЕТЛЕНИЕ ЦВЕТА")
    print("Введите 'back' в любой момент для возврата в меню")
    
    color = get_valid_color()
    if color is None:
        return
        
    percent = get_valid_percent("осветления")
    if percent is None:
        return
    
    try:
        result = lighten(color, percent)
        display_color_change(color, result, "осветлен", percent)
    except Exception as e:
        print(f"Ошибка при осветлении: {e}")


def darken_interactive():
    """Интерактивное затемнение цвета"""
    print("\nЗАТЕМНЕНИЕ ЦВЕТА")
    print("Введите 'back' в любой момент для возврата в меню")
    
    color = get_valid_color()
    if color is None:
        return
        
    percent = get_valid_percent("затемнения")
    if percent is None:
        return
    
    try:
        result = darken(color, percent)
        display_color_change(color, result, "затемнен", percent)
    except Exception as e:
        print(f"Ошибка при затемнении: {e}")

def show_examples():
    """Показ примеров из задания"""
    print("\nПРИМЕРЫ ИЗ ЗАДАНИЯ")
    print("═" * 50)
    
    examples = [
        ("lighten", "#000000", 100, "#FFFFFF"),
        ("darken", "#99CCFF", 50, "#4C6680"),
        ("darken", "#45A1F0", 50, "#225078")
    ]
    
    for i, (func, color, percent, expected) in enumerate(examples, 1):
        try:
            if func == "lighten":
                result = lighten(color, percent)
            else:
                result = darken(color, percent)
                
            status = "ПРОЙДЕН" if result == expected else "НЕ ПРОЙДЕН"
            
            print(f"Пример {i}:")
            print(f"  {func}('{color}', {percent})")
            print(f"  Ожидается: {expected}")
            print(f"  Получено:  {result}")
            print(f"  Статус: {status}")
            
            # Визуализация
            original_block = f"\033[48;2;{int(color[1:3], 16)};{int(color[3:5], 16)};{int(color[5:7], 16)}m    \033[0m"
            result_block = f"\033[48;2;{int(result[1:3], 16)};{int(result[3:5], 16)};{int(result[5:7], 16)}m    \033[0m"
            print(f"  Визуально: {original_block} → {result_block}")
            print()
            
        except Exception as e:
            print(f"Ошибка в примере {i}: {e}")
            print()


def main_menu():
    """Главное меню программы"""
    while True:
        print("\n" + "═" * 60)
        print("COLOR FUNCTIONS - РАБОТА С ЦВЕТАМИ")
        print("═" * 60)
        print("1. Осветлить цвет")
        print("2. Затемнить цвет") 
        print("3. Показать примеры из задания")
        print("4. Выход")
        print("═" * 60)
        
        choice = input("Выберите действие (1-6): ").strip()
        
        if choice == "1":
            lighten_interactive()
        elif choice == "2":
            darken_interactive()
        elif choice == "3":
            show_examples()
            #test_examples()
        elif choice == "4":
            print("\nДо свидания!")
            break
        else:
            print("Неверный выбор. Пожалуйста, выберите от 1 до 6.")


if __name__ == "__main__":
    main_menu()