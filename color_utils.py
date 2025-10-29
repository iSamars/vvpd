def lighten(color: str, percent: int) -> str:
    """
    Осветляет цвет на указанный процент.
    
    Args:
        color: строка формата "#RRGGBB"
        percent: процент осветления (0-100)
    
    Returns:
        строка формата "#RRGGBB" с осветленным цветом
    """
    if not (0 <= percent <= 100):
        raise ValueError("Процент должен быть в диапазоне от 0 до 100")
    
    if not (color.startswith('#') and len(color) == 7):
        raise ValueError("Цвет должен быть в формате #RRGGBB")
    
    # Убираем символ # и преобразуем в RGB
    hex_color = color[1:]
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)

    rval = 255 if r == 0 else r
    gval = 255 if r == 0 else r
    bval = 255 if r == 0 else r
    
    # Осветление: двигаемся к белому (#ffffff)
    r = int(round(r + ((rval)/100 * percent), 0))
    g = int(round(g + ((gval)/100 * percent), 0))
    b = int(round(b + ((bval)/100 * percent), 0))
    
    # Обеспечиваем границы 0-255
    r = max(0, min(255, r))
    g = max(0, min(255, g))
    b = max(0, min(255, b))
    
    # Возвращаем в hex формате
    return f"#{r:02X}{g:02X}{b:02X}"


def darken(color: str, percent: int) -> str:
    """
    Затемняет цвет на указанный процент.
    
    Args:
        color: строка формата "#RRGGBB"
        percent: процент затемнения (0-100)
    
    Returns:
        строка формата "#RRGGBB" с затемненным цветом
    """
    if not (0 <= percent <= 100):
        raise ValueError("Процент должен быть в диапазоне от 0 до 100")
    
    if not (color.startswith('#') and len(color) == 7):
        raise ValueError("Цвет должен быть в формате #RRGGBB")
    
    # Убираем символ # и преобразуем в RGB
    hex_color = color[1:]
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    
    # Затемнение: двигаемся к черному (#000000)
    r = int(round(r - ((r)/100 * percent), 0))
    g = int(round(g - ((g)/100 * percent), 0))
    b = int(round(b - ((b)/100 * percent), 0))
    
    # Обеспечиваем границы 0-255
    r = max(0, min(255, r))
    g = max(0, min(255, g))
    b = max(0, min(255, b))
    
    # Возвращаем в hex формате
    print(f"raw:{r},{g},{b}")
    return f"#{r:02X}{g:02X}{b:02X}"