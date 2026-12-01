import pandas as pd
import os

class DataLoader:
    def __init__(self, filepath):
        self.filepath = filepath

    def load_csv(self):
        """Wczytuje CSV z obsługą błędów"""
        try:
            if not os.path.exists(self.filepath):
                raise FileNotFoundError(f"Nie znaleziono pliku pod ścieżką: {self.filepath}")
            df = pd.read_csv(self.filepath)
            print(f" Wczytano plik. Liczba wierszy: {len(df)}")
            return df
        except FileNotFoundError as e:
            print(f"Nie znaleziono pliku. Błąd: {e}")
            return None
        except Exception as e:
            print(f"Wystąpił błąd: {e}")
            return None