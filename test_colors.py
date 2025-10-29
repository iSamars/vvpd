from color_utils import lighten, darken


def test_examples():
    """Тестирование примеров из задания"""
    print("=== Примеры из задания ===")
    
    # Пример 1
    result1 = lighten("#000000", 100)
    print(f"lighten('#000000', 100) = {result1}")
    print(f"Ожидается: #FFFFFF")
    print(f"Результат: {'ПРОЙДЕН' if result1 == '#FFFFFF' else 'НЕ ПРОЙДЕН'}")
    print()
    
    # Пример 2
    result2 = darken("#99CCFF", 50)
    print(f"darken('#99CCFF', 50) = {result2}")
    print(f"Ожидается: #4C6680")
    print(f"Результат: {'ПРОЙДЕН' if result2 == '#4C6680' else 'НЕ ПРОЙДЕН'}")
    print()
    
    # Пример 3
    result3 = darken("#45A1F0", 50)
    print(f"darken('#45A1F0', 20) = {result3}")
    print(f"Ожидается: #225078")
    print(f"Результат: {'ПРОЙДЕН' if result3 == '#225078' else 'НЕ ПРОЙДЕН'}")
    print()


def test_additional_examples():
    """Дополнительные примеры"""
    print("=== Дополнительные примеры ===")
    
    # Осветление красного
    red_light = lighten("#FF0000", 50)
    print(f"lighten('#FF0000', 50) = {red_light}")
    
    # Затемнение зеленого
    green_dark = darken("#00FF00", 30)
    print(f"darken('#00FF00', 30) = {green_dark}")
    
    # Осветление синего
    blue_light = lighten("#0000FF", 25)
    print(f"lighten('#0000FF', 25) = {blue_light}")
    
    # Затемнение серого
    gray_dark = darken("#808080", 50)
    print(f"darken('#808080', 50) = {gray_dark}")
    
    # Осветление желтого
    yellow_light = lighten("#FFFF00", 10)
    print(f"lighten('#FFFF00', 10) = {yellow_light}")


if __name__ == "__main__":
    test_examples()
    test_additional_examples()