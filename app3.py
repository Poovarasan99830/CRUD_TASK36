from flask import Flask,request,render_template,redirect,url_for
from flask_sqlalchemy import SQLAlchemy



app=Flask(__name__)

# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///user1.db'  # SQLite database file
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:1234@localhost/students'
db=SQLAlchemy(app)

class task(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(100),nullable=True)
    completed=db.Column(db.Boolean,default=False)


# #CRUD


@app.route("/create",methods=["GET","POST"])
def create():
    if request.method=="POST":
        get_id=request.form.get("id")
        get_title=request.form.get("title")

        new_task=task(id=get_id,title=get_title)  #create the object for pass the data to table 
        db.session.add(new_task)                   #pass the  data into table
        db.session.commit()                        #save the data or table
        return redirect(url_for('display'))
    return render_template("task.html")
        


# * `db.session` is **a temporary workspace that SQLAlchemy uses to track changes** to your objects (like `new_task`).
# * `add()` tells SQLAlchemy: “Hey, I want to insert this into the database.”
# * `commit()` tells SQLAlchemy: “Save all changes in this session to the database.”



@app.route("/display")
def display():
    result=task.query.all()
    return render_template("task.html",get_result=result)


@app.route("/update/<int:id>")
def update(id):
    data=task.query.get(id)
    data.completed=True
    db.session.commit()
    return redirect(url_for('display'))



@app.route("/delete/<int:id>")
def delete(id):
    data=task.query.get(id)
    db.session.delete(data)
    db.session.commit()
    return redirect(url_for('display'))



if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)