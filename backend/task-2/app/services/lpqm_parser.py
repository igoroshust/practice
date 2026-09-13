import xml.etree.ElementTree as ET

def _get_text(parent, tag):
    """
    Безопасное получение текста для дочернего элемента
    parent - родительский элемент, tag - дочерний
    """
    elem = parent.find(tag)  # Найти первый дочерний элемент с именем tag
    return elem.text if elem is not None and elem.text else ""  # Вернуть текст элемента, если он существует, иначе - пустую строку

def parse_lpqm(file_path):
    """Парсинг LPQM XML-файла"""
    with open(file_path, "rb") as f:  # Открываем файл для чтения байтов
        raw = f.read()  # Считываем всё содержимое в переменную raw
        
    for encoding in ("cp1251", "utf-8"):  # Перебираем список кодировок по очереди
        try:  # Пытаемся декодировать
            decoded = raw.decode(encoding)  # Декодируем байты в строку с текущей кодировкой
            break  # Если успешно – выходим из цикла
        except (UnicodeDecodeError, ValueError):  # Если декодирование не удалось
            continue  # Переходим к следующей кодировке
    else:  # Если ни одна кодировка не подошла
        raise ValueError("Не удалось определить кодировку XML-файла")  # Вызываем ошибку
    root = ET.fromstring(decoded)  # Создаём XML-дерево из строки, root - корневой эллемент (<ZL_LIST>)
    
    zglvs = []  # Список для хранения найденных записей ZGLV
    
    # Поиск всех элементов <ZGLV> в дереве <XML> 
    for zglv in root.findall('.//ZGLV'):  # .// - поиск на любой глубине, ZGLV - имя тега
        # Создаём словарь с данными из элемента ZGLV
        cat = {
            "version": _get_text(zglv, "VERSION"),  # Получаем текст <VERSION>
            "data": _get_text(zglv, "DATA"),
            "filename": _get_text(zglv, "FILENAME"),
            "year": _get_text(zglv, "YEAR"),
            "code_mo": _get_text(zglv, "CODE_MO"),
        }
        
        zglvs.append(cat)  # Добавляем словарь в список
        
    return zglvs  # Возвращаем список словарей с данными всех ZGLV
