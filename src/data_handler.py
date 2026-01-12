import pandas as pd
import os

class DataHandler:
    """Manages dataset load and querying"""

    """initilaise and load the csv file"""
    def __init__(self, csv_path): 
        self.csv_path = csv_path # stores the path
        self.dataframe = None # initialise dataframe as empty
        self.load_data() # loads the CSV immediately

    """loads CSV into pandas dataframe"""
    def load_data(self):
        try: 
            if not os.path.exists(self.csv_path):
                raise FileNotFoundError(f"CSV file not found at {self.csv_path}")
            
            self.dataframe = pd.read_csv(self.csv_path)
            print(f"loaded: {len(self.dataframe)} rows, {len(self.dataframe.columns)} columns")
            print(f"columns: {', '.join(self.dataframe.columns.tolist())}")

        except Exception as e:
            print(f"Error loading CSV: {e}")
            raise

    """searches for rows where column contains the search value"""
    def search_by_column(self, column_name, value):
        if column_name not in self.dataframe.columns:
            return None

        # for each row check if the column contains the value
        # case = False == case insensitive
        # na = False == treat NaN as False (as it will auto be treated as matched)
        # mask is a list of T/F to indicate which row index has the value
        mask = self.dataframe[column_name].astype(str).str.contains(value, case=False, na=False)
        
        # returns a new dataframe with only the matched rows
        return self.dataframe[mask]
