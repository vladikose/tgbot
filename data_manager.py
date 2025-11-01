import pandas as pd
from ftp_handler import FTPHandler
from config import REGIONS

class DataManager:
    def __init__(self):
        self.ftp_handler = FTPHandler()
        self.df = None
        self.load_data()

    def load_data(self):
        """Загружает данные из FTP"""
        self.df = self.ftp_handler.get_dataframe()
        if self.df is not None:
            # Приводим названия колонок к нижнему регистру для удобства
            self.df.columns = self.df.columns.str.lower()

    def search_products(self, query):
        """Поиск товаров по артикулу или названию"""
        if self.df is None:
            self.load_data()

        if self.df is None:
            return "Данные временно недоступны"

        query = str(query).lower()

        # Ищем по артикулу и названию
        mask = (self.df['артикул'].astype(str).str.lower().str.contains(query) |
                self.df['наименование'].str.lower().str.contains(query))

        results = self.df[mask]

        if len(results) == 0:
            return "Товары не найдены"

        return results.head(10)  # Ограничиваем вывод 10 результатами

    def format_product_info(self, product):
        """Форматирует информацию о товаре"""
        return f"Артикул: {product['артикул']}\n" \
               f"Наименование: {product['наименование']}\n" \
               f"Цена: {product['цена']}\n" \
               f"Остаток: {product['остаток']}"

    def get_regions_keyboard(self):
        """Создает клавиатуру для выбора региона"""
        from telegram import ReplyKeyboardMarkup
        regions = list(REGIONS.keys())
        keyboard = [regions[i:i+2] for i in range(0, len(regions), 2)]
        return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)

    def get_manager_info(self, region):
        """Возвращает информацию о менеджере региона"""
        if region in REGIONS:
            manager_info = REGIONS[region]
            return f"Регион: {region}\n" \
                   f"Менеджер: {manager_info['manager']}\n" \
                   f"Телефон: {manager_info['phone']}"
        return "Регион не найден"