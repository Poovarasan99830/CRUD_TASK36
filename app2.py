# from flask import Flask, render_template, request, redirect, url_for

# app = Flask(__name__)

# # In-memory table
# users = []
# id_counter = 1

# # READ + ADD PAGE
# @app.route("/")
# def index():
#     return render_template("index1.html", users=users)

# # CREATE
# @app.route("/add", methods=["POST"])
# def add_user():
#     global id_counter
#     users.append({
#         "id": id_counter,
#         "name": request.form["name"],
#         "email": request.form["email"]
#     })
#     id_counter += 1
#     return redirect(url_for("index"))

# # OPEN UPDATE FORM (SEPARATE PAGE)
# @app.route("/edit/<int:id>")
# def edit_user(id):
#     # user = next((u for u in users if u["id"] == id), None)
#     user = None
#     for u in users:
#         if u["id"] == id:
#             user = u
#             break

#     if not user:
#         return "User not found", 404
#     return render_template("edit.html", user=user)

# # UPDATE
# @app.route("/update/<int:id>", methods=["POST"])
# def update_user(id):
#     for user in users:
#         if user["id"] == id:
#             user["name"] = request.form["name"]
#             user["email"] = request.form["email"]
#             break
#     return redirect(url_for("index"))

# # DELETE
# @app.route("/delete/<int:id>")
# def delete_user(id):
#     global users
#     users = [u for u in users if u["id"] != id]
#     return redirect(url_for("index"))

# if __name__ == "__main__":
#     app.run(debug=True)





# from flask import Flask,request,render_template
# import sqlite3

# app=Flask(__name__)


# DATABASE='mydatabase1.db'




# def create_table():
#     connection=sqlite3.connect(DATABASE)
#     con=connection.cursor()
#     con.execute(
#        """
# CREATE TABLE IF NOT EXISTS users (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT NOT NULL,
#     age INTEGER,
#     email TEXT UNIQUE
# )
# """
#     )
#     connection.commit()
#     connection.close()

   

# @app.route("/add",methods=["GET","POST"])
# def add():
#     if request.method=="POST":
#         get_user=request.form.get("username")
#         get_email=request.form.get("email")
#         get_password=request.form.get("password")


#         connection=sqlite3.connect(DATABASE)
#         con=connection.cursor()
#         con.execute(
#            'INSERT INTO users (name,age,email) VALUES (?,?,?)', (get_user,get_password,get_email))
#         connection.commit()
#         connection.close()
#         return "data inserted..."
    
#     return render_template("register.html")

# @app.route("/update/<int:id>",methods=["GET","POST"])
# def update(id):
 
#     if request.method == "POST":
#         username = request.form['name']
#         email = request.form['email']
#         id=request.form.get("id")

#         connection=sqlite3.connect(DATABASE)
#         con=connection.cursor()
#         con.execute("UPDATE users SET name=?, email=? WHERE id=?",
#                     (username, email, id))
#         connection.commit()
#         connection.close()
#         return "data updated..!"

#     else:
#         connection=sqlite3.connect(DATABASE)
#         con=connection.cursor()
#         con.execute("SELECT * FROM users WHERE id=?", (id,))
#         data=con.fetchone()
#         connection.close()
#         return render_template("edit.html",get_data=data)



 

# if __name__=="__main__":
#     # create_table()
#     app.run(debug=True)



# pip install flask_mysqldb

from flask import Flask,request,render_template
from flask_mysqldb import MySQL

app=Flask(__name__)



app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] ='1234'
app.config['MYSQL_DB'] = 'students'

m= MySQL(app) 
 

@app.route("/add",methods=["GET","POST"])
def add():
    if request.method=="POST":
        username=request.form.get("username")
        age=request.form.get("age")

        cursor = m.connection.cursor()
        cursor.execute("INSERT INTO studet_data(name,age) VALUES (%s, %s)", (username,age))
        m.connection.commit()
        cursor.close()
        return "Data inserted successfully!"
    return render_template("student.html")





if __name__=="__main__":
    app.run(debug=True)