import pandas as pd

class CSVFileProcess:
    def process_file(PATH):
        dataframe = pd.read_csv(PATH)
class JSONFileProcess:
    def process_file(PATH):
        dataframe = pd.read_json(PATH)
class XLSXFileProcess:
    def process_file(PATH):
        dataframe = pd.read_excel(PATH)
class DataLoaderFactory:

    @staticmethod
    def unified_data(PATH):
        if PATH.endswith(".csv"):
            data = CSVFileProcess(PATH)
        elif PATH.endswith(".json"):
            data = JSONFileProcess(PATH)
        elif PATH.endswith(".xlsx",".xls"):
            data = XLSXFileProcess(PATH)
        else : 
            return "Invalid File type. Please check the file or path ( File Should be in '.csv','.json' or '.xlsx' format.)"