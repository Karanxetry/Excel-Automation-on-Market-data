from sqlalchemy import create_engine
import psycopg2
def dataBase(username,password,host,port,database):
    try:
        engine=create_engine(f'postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}')
        conn=psycopg2.connect(
            host=host,
            database=database,
            user=username,
            password=password
        )
        cursor=conn.cursor()
        return engine, conn, cursor 
    
    except Exception as e:
        print(f'Database connection unsuccessfull: {e}')
        exit()
        
def dataBaseInsertion(engine,detailed,summary):
    try:
        detailed.to_sql('detailed_report',con=engine,if_exists='append',index=False)
        summary.to_sql('summary_report',con=engine,if_exists='append',index=False)
        return True
    except Exception as e:
        print(f'{e}')
        return f'{e}'
        


