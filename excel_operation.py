import pandas as pd
import openpyxl
import os
def seperateExcelTables(filePath):
    try:
        for file in os.listdir(filePath):
            filePath=os.path.join(filePath,file)
            df=pd.read_excel(filePath)
            # print(df)
            
            for row in range(len(df)):
                if 'summary' in ' '.join(df.iloc[row,:].astype (str)).lower():
                    print(row)
                    break
                
            firstTable=df.iloc[4:row,:]
            secondTable=df.iloc[row+1:,:7]
            firstTable.columns=[   
                        'date_column',
                        'hour',
                        'time_block',
                        'purchase_bid_mw',
                        'sell_bid_mw',
                        'mcv_mw',
                        'scheduled_volume',
                        'mcp_rs_mwh'
                    ]
            
            secondTable.columns=[
                            "date",
                            "summary",
                            "purchase_bid",
                            "sell_bid",
                            "mcv",
                            "final_scheduled",
                            "mcp"
                        ]
        return firstTable, secondTable
        # print(secondTable)
        # print(firstTable)
    except Exception as e:
        print(e)
        exit()
# seperateExcelTables()