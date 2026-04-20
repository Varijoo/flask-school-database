import pathlib
import sqlite3
import pandas as pd


path = pathlib.Path().cwd()


def create_db(db_name, filename, table_name):
    file_path = path/ filename

    con = sqlite3.connect('School.db')
    cursor = con.cursor()

    students = pd.read_csv('students_1.csv') 
    students.to_sql(table_name , con , index = False, if_exists="replace") # insert the data into the specified table 

    result = cursor.execute("SELECT * FROM students").fetchall()  # execute a select statement as f-string and print results to verify insertion
    print(result) 
    
    con.commit()# commit the changes to the database
    con.close() # close the connection


if __name__=="__main__":
    db_name = "School.db"
    filename = "students_1.csv"
    table_name = "students"
    create_db(db_name, filename, table_name)
