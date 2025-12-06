
def logs(conn,cursor,taskName,logType,message):
    query = """
        INSERT INTO process_log (process_name, task_name, log_type, log_message)
        VALUES (%s, %s, %s, %s)
    """
    values = ('DAM Excel Automation', taskName, logType, message)
    cursor.execute(query, values)
    conn.commit()