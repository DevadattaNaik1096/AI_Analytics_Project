import pandas as pd
from abc  import ABC , abstractmethod

# Abstract   Class Data loader 
class DataLoader(ABC):

    @abstractmethod
    def unified_data(self,Folder_path:str ) -> pd.DataFrame:
        pass

class LoadCSV(DataLoader):
    def process_file(self,Folder_path:str ) -> pd.DataFrame:
        return pd.read_csv(Folder_path)
        
class LoadJSON(DataLoader):
    def process_file(self,Folder_path:str ) -> pd.DataFrame:
        return pd.read_json(Folder_path)
    
class LoadXL(DataLoader):
    def process_file(self,Folder_path:str ) -> pd.DataFrame:
        return pd.read_excel(Folder_path)

# Data Loader Factory
class DataLoaderFactory:

    @staticmethod
    def unified_data(Folder_path):
        if Folder_path.endswith(".csv"):
            return LoadCSV(Folder_path)
        elif Folder_path.endswith(".json"):
            return LoadJSON(Folder_path)
        elif Folder_path.endswith(".xlsx",".xls"):
            return LoadXL(Folder_path)
        else : 
            return "Invalid File type. Please check the file or path ( File Should be in '.csv','.json' or '.xlsx' format.)"
        
if __name__ ==  "__main__":
    data  = DataLoaderFactory.unified_data(Folder_path="wine.csv")
    print(data.head())