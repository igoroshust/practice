# python manage.py load_zglv "D:\Applications\tfoms_test_task\backend\materials\LPQM750025T75_193.xml"

from django.core.management.base import BaseCommand  # Импорт базового класса для Django-команд
from app.models import ZGLV
from app.services.lpqm_parser import parse_lpqm


class Command(BaseCommand):  # Класс команды, Django автоматически находит метод handle()
    help = 'Загрузка для ZGLV'  # Описание команды --help
    
    def add_arguments(self, parser):  # Метод для определения аргументов команды
        parser.add_argument("xml_file", type=str, help="Путь к XML-файлу")  # Обязательный аргумент: путь к файлу
        
    def handle(self, *args, **options):  # Основной метод, выполняется при запуске команды
        xml_file = options["xml_file"]  # Получить переданный путь к файлу из аргументов
        self.stdout.write(f"Парсинг файла: {xml_file}")  # Выводим сообщение о начале парсинга
        
        zglvs = parse_lpqm(xml_file)  # Вызываем парсер, получаем список словарей с данными ZGLV
        self.stdout.write(f"Найдено записей: {len(zglvs)}")
        
        created = 0
        updated = 0
        
        for zglv_data in zglvs:  # Проходимся по каждому словарю из результатов парсинга
            obj, created_flag = ZGLV.objects.update_or_create(  # Находим или создаём запись в БД
                filename=zglv_data["filename"],  # Условия поиска
                defaults={
                    # Данные для обновления/создания
                    "version": zglv_data["version"],
                    "data": zglv_data["data"],
                    "filename": zglv_data["filename"],
                    "year": zglv_data["year"],
                    "code_mo": zglv_data["code_mo"],
                }
            )
            
            if created_flag:
                created += 1
            else:
                updated += 1
                
        self.stdout.write(self.style.SUCCESS(f'Создано: {created}'))
        self.stdout.write(self.style.SUCCESS(f'Обновлено: {updated}'))

