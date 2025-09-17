import pandas as pd
import os

def load_files(folder):
    files = {}
    for file_name in os.listdir(folder):
        path = os.path.join(folder, file_name)
        if file_name.endswith('.csv'):
            df = pd.read_csv(path)
        elif file_name.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(path)
        else:
            continue
        files[file_name] = df
    return files