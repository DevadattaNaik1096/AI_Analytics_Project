from llm_ollama import CustomLangOllama
from  data_Loader import DataLoaderFactory
import pandas as pd
import sys
from pathlib import Path

input_arg  = sys.argv[-1]
file_path  = Path(input_arg)
llm = CustomLangOllama()



def data_summerizer(file_path:Path,instruction:str ):
    dataframe = DataLoaderFactory.unified_data(file_path)
    df_csv = dataframe.to_csv(index=False)
    prompt = f"""
    You are a senior data analyst.

    You will be given:
    1. A dataset (in CSV)
    2. A user instruction (natural language query) if not  given understand the data 

    Your task is to:
    - Understand the dataset structure
    - Interpret the user’s instruction
    - if user instructuon not gien Analyze the data accordingly
    - Return clear, structured insights
    
    OUTPUT FORMAT (STRICT):

    1. Summary:
    - Overview of dataset

    2. Key Insights:
    - Bullet points of important findings

    3. Answer to Instruction:
    - Direct answer to the users query

    4. patterns
    - Any noticeable trends or relationships

    5. Anomalies if there :
    - Outliers or unusual values

    User instruction : {instruction}
    
    here is the dataset:
    {df_csv}
    """
    return llm.invoke(prompt)

if file_path.exists:
    prompt =" ".join(sys.argv[1:-1])
    response = data_summerizer(file_path=file_path,instruction=prompt)
    print(response)
else:
    prompt = sys.argv[1]
    print(llm.invoke(prompt))


"""
# in depth value columns valu  and statistics of every column 

# exploratory  analysy 

# format for specific   data 

section to the  out put    

pydantic  to   check  the response format  

abstract base class ke jagah protocol 

# concurancy 
# try threading for  multiple  output at same time

### Pipeline structure 
"""
