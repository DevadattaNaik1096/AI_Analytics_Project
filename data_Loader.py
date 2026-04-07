import pandas as pd
from abc  import ABC , abstractmethod
from pathlib import Path

# Abstract   Class Data loader 
class DataLoader(ABC):

    @abstractmethod
    def process_file(self,file_path:Path ) -> pd.DataFrame:
        pass

class LoadCSV(DataLoader):
    def __init__(self):
        super().__init__()

    def process_file(self,file_path:Path ) -> pd.DataFrame:
        return pd.read_csv(file_path)
        
class LoadJSON(DataLoader):
    def __init__(self):
        super().__init__()

    def process_file(self,file_path:Path ) -> pd.DataFrame:
        return pd.read_json(file_path)
    
class LoadXL(DataLoader):
    def __init__(self):
        super().__init__()

    def process_file(self,file_path:Path ) -> pd.DataFrame:
        return pd.read_excel(file_path)

# Data Loader Factory
class DataLoaderFactory:
    
    @staticmethod
    def unified_data(file_path:Path) -> pd.DataFrame:
        sfx = file_path.suffix.lower()
        if sfx == ".csv":
            loader = LoadCSV()
        elif sfx == ".json":
            loader = LoadJSON()
        elif sfx in (".xlsx",".xls"):
            loader = LoadXL()
        else : 
            raise ValueError(
                "Invalid File type. Please check the file or path ( File Should be in '.csv','.json' or '.xlsx' format.)"
                )
        return loader.process_file(file_path)




