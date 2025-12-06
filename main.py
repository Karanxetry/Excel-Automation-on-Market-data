from config import HOST, PASSWORD, USERNAME, PORT, DATABASE, input_path
from database_operation import dataBase
from excel_presence import checkExcelPresence
from excel_operation import seperateExcelTables
from database_operation import dataBaseInsertion
from logger import logs
def main():
    # DATABASE CONNECTION.....................

    try:
        engine,conn,cursor=dataBase(username=USERNAME,password=PASSWORD,host=HOST,port=PORT,database=DATABASE)
        if engine and conn and cursor:
            logs(conn=conn,cursor=cursor,taskName='Database connection',logType='info',message='Database connection successfull')
        else:
            logs(conn=conn,cursor=cursor,taskName='Database connection',logType='Error',message='Database connection unsuccessfull')

    except Exception as e:
        print(f'failed: {e}')
        logs(conn=conn,cursor=cursor,taskName='Database connection',logType='Error',message=f'{e}')
        exit()
# CHECKING IF EXCEL FILE PRESENT IN THE INPUT FOLDER

    try:
        value=checkExcelPresence(input_path)
        if value=='True' or value is True:
            print('Excel found successfully......')
            logs(conn=conn,cursor=cursor,taskName='Checking presence of excel file',logType='info',message='Excel found')
        elif value=='Excel absent':
            logs(conn=conn,cursor=cursor,taskName='Checking presence of excel file',logType='Error',message=value)
        else:
            logs(conn=conn,cursor=cursor,taskName='Checking presence of excel file',logType='Error',message=value)

    except Exception as e:
        print(f'fail: {e}')
        logs(conn=conn,cursor=cursor,taskName='Checking presence of excel file',logType='Error',message=f'{e}')
        exit()

#SEPERATING TWO TABLES ...................

    try:
        detailedTable,summaryTable=seperateExcelTables(filePath=input_path)
        
        logs(conn=conn,cursor=cursor,taskName='Distinguishing two tables',logType='info',message='Tables successfully distinguished')
    except Exception as e:
        logs(conn=conn,cursor=cursor,taskName='Distinguishing two tables',logType='Error',message=f'{e}')
        exit()
#INSERTING BOTH TABLES INTO DATABASE..............

    try:
        value=dataBaseInsertion(detailed=detailedTable,summary=summaryTable,engine=engine)
        if value==True:
            logs(conn=conn,cursor=cursor,taskName='Database insertion',logType='info',message='Both tables successfully inserted into database')
        else:
            logs(conn=conn,cursor=cursor,taskName='Database insertion',logType='Error',message=f'{value}')
    except Exception as e:
        logs(conn=conn,cursor=cursor,taskName='Database insertion',logType='Error',message=f'{e}')

    


        
main()




    
        

