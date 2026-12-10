import os 

OUTPUT_FOLDER='output'

os.makedirs(OUTPUT_FOLDER,exist_ok=True)

CSV_FILE=os.path.join(OUTPUT_FOLDER,'flights.csv')

EXCEL_FILE=os.path.join(OUTPUT_FOLDER,'flights.xlsx')

