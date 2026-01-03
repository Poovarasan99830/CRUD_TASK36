# from flask import Flask, render_template, request, redirect, session, url_for, flash
# from flask_sqlalchemy import SQLAlchemy
# from werkzeug.security import generate_password_hash, check_password_hash


# app = Flask(__name__)


# app.secret_key = "supersecretkey"


# # Database connection
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app4.db'
# db = SQLAlchemy(app)

# # User model
# class User1(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(150), unique=True, nullable=False)
#     password = db.Column(db.String(200), nullable=False)

# # Task model
# class Task1(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     title = db.Column(db.String(200), nullable=False)
#     completed = db.Column(db.Boolean, default=False)





# # ------------------- AUTH ROUTES -------------------


# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         get_username = request.form['username']
#         get_password = request.form['password']

#         user = User1.query.filter_by(username=get_username).first()
        
#         if user and check_password_hash(user.password, get_password):
#             session['user_id'] = user.id
#             session['username'] = user.username
#             flash("Login successful!", "success")
#             return redirect('/display')
#         else:
#             flash("Invalid credentials", "danger")
#     return render_template('login.html')

# # ------------------- AUTH ROUTES -------------------
# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         get_username = request.form['username']
#         get_password = generate_password_hash(request.form['password'])
#         if User1.query.filter_by(username=get_username).first():
#             flash("Username already exists!", "warning")
#             return redirect('/register')
#         new_user = User1(username=get_username, password=get_password)
#         db.session.add(new_user)
#         db.session.commit()
#         flash("User registered successfully! Please login.", "success")
#         return redirect('/login')
#     return render_template('register.html')






# @app.route('/display')
# def display():
#     if 'user_id' not in session:
#         return redirect('/login')
#     data = Task1.query.all()
#     return render_template('task1.html', received=data)





# @app.route('/add', methods=['POST'])
# def add_task():
#     # if 'user_id' not in session:
#     #     return redirect('/login')
#     get_title = request.form.get('title')
#     new_task = Task1(title=get_title, completed=False)
#     db.session.add(new_task)
#     db.session.commit()
#     flash("Task added successfully!", "success")
#     return redirect(url_for('display'))



# @app.route("/logout")
# def logout():
#     session.clear()
#     return "session deleted!.."


# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()
#     app.run(debug=True)
