import os
from dotenv import load_dotenv

load_dotenv()

# FTP настройки
FTP_HOST = os.getenv('FTP_HOST')
FTP_USER = os.getenv('FTP_USER')
FTP_PASS = os.getenv('FTP_PASS')
FTP_FILE_PATH = os.getenv('FTP_FILE_PATH')

# Telegram настройки
BOT_TOKEN = os.getenv('BOT_TOKEN')

# Регионы и менеджеры
REGIONS = {
    'Москва': {'manager': 'Иван Петров', 'phone': '+7-999-123-45-67'},
    'Санкт-Петербург': {'manager': 'Мария Сидорова', 'phone': '+7-999-765-43-21'},
    'Новосибирск': {'manager': 'Алексей Козлов', 'phone': '+7-999-111-22-33'},
    'Екатеринбург': {'manager': 'Ольга Новикова', 'phone': '+7-999-444-55-66'},
    'Казань': {'manager': 'Дмитрий Волков', 'phone': '+7-999-777-88-99'}
}