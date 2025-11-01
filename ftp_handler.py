import ftputil
import pandas as pd
from config import FTP_HOST, FTP_USER, FTP_PASS, FTP_FILE_PATH
import tempfile
import os

class FTPHandler:
    def __init__(self):
        self.host = FTP_HOST
        self.user = FTP_USER
        self.password = FTP_PASS
        self.file_path = FTP_FILE_PATH

    def download_csv(self):
        """Загружает CSV файл с FTP"""
        try:
            with ftputil.FTPHost(self.host, self.user, self.password) as host:
                temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.csv')
                host.download(self.file_path, temp_file.name)
                return temp_file.name
        except Exception as e:
            print(f"Ошибка загрузки с FTP: {e}")
            return None

    def get_dataframe(self):
        """Возвращает DataFrame из CSV файла"""
        csv_file = self.download_csv()
        if csv_file:
            try:
                df = pd.read_csv(csv_file, encoding='utf-8')
                os.unlink(csv_file)  # Удаляем временный файл
                return df
            except Exception as e:
                print(f"Ошибка чтения CSV: {e}")
                return None
        return None