from flask import Flask , render_template
import sqlite3
import pathlib


App = Flask(__name__)


base_path = pathlib.Path().cwd()
db_name = "School.db"
File_path = base_path / db_name

@App.route("/")
def index():
    return render_template("index_fillin.html")    


@App.route("/about")
def about():
    return render_template("about.html")    

@App.route("/data")
def data():
    con = sqlite3.connect(File_path)
    cursor = con.cursor()
    students = cursor.execute("SELECT * FROM students").fetchall()
    con.close()
    
    return render_template("data_table_fillin.html", students = students)


if __name__=="__main__":
    App.run(debug = True)