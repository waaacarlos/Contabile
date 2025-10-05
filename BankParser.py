from abc import ABC, abstractmethod
import pandas as pd


class BankParser(ABC):
    def __init__(self, filepath):
        self.filepath = filepath

    @property
    @abstractmethod
    def bank(self):
        """Nome della banca"""

    @property
    @abstractmethod
    def startrow(self):
        """Riga di intestazione della tabella"""

    @property
    @abstractmethod
    def columns(self):
        """Colonne"""

    def parse(self) -> pd.DataFrame:
        if self.filepath.suffix.lower() == ".csv":
            df = pd.read_csv(self.filepath, header=self.startrow)
        elif self.filepath.suffix.lower() in [".xls", ".xlsx"]:
            df = pd.read_excel(self.filepath, header=self.startrow)
        else:
            raise ValueError(f"Formato file non supportato: {self.filepath.suffix}")
        # Normalizza colonne
        df.rename(columns=self.columns, inplace=True)
        df['banca'] = self.bank
        df['data'] = pd.to_datetime(df['data'], errors='coerce')
        df['importo'] = pd.to_numeric(df['importo'], errors='coerce')
        return df[['data', 'banca', 'categoria', 'descrizione', 'dettagli', 'importo']]


class SatispayParser(BankParser):
    @property
    def columns(self):
        return {
            'Data': 'data',
            'Tipo': 'categoria',
            'Nome': 'descrizione',
            'Stato': 'dettagli',
            'Importo': 'importo'
        }

    @property
    def startrow(self):
        return 0

    @property
    def bank(self):
        return "Satispay"

    def __init__(self, filepath):
        super().__init__(filepath)


class BBVAParser(BankParser):
    @property
    def columns(self):
        return {
            'D. Valuta': 'data',
            'Causale': 'categoria',
            'Osservazioni': 'descrizione',
            'Movimento': 'dettagli',
            'Importo': 'importo'
        }

    @property
    def startrow(self):
        return 4

    @property
    def bank(self):
        return "BBVA"

    def __init__(self, filepath):
        super().__init__(filepath)


class RevolutParser(BankParser):
    @property
    def columns(self):
        return {
            'Data di inizio': 'data',
            'Tipo': 'categoria',
            'Descrizione': 'descrizione',
            'State': 'dettagli',
            'Importo': 'importo'
        }

    @property
    def startrow(self):
        return 0

    @property
    def bank(self):
        return "Revolut"

    def __init__(self, filepath):
        super().__init__(filepath)


class IntesaParser(BankParser):
    @property
    def columns(self):
        return {
            'Data': 'data',
            'Categoria ': 'categoria',
            'Operazione': 'descrizione',
            'Dettagli': 'dettagli',
            'Importo': 'importo'
        }

    @property
    def startrow(self):
        return 18

    @property
    def bank(self):
        return "Intesa San Paolo"

    def __init__(self, filepath):
        super().__init__(filepath)
