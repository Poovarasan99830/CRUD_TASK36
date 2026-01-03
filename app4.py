# from flask import Flask,make_response,request,session


# app=Flask("__name__")



# @app.route("/demo")
# def demo():
#     response = make_response()
#     response.set_cookie("username", "poovarasan", max_age=60)
#     # response.headers["X-Test"] = "HelloHeader"
#     response.status_code = 404
#     return response



# # 1️⃣ Set cookie
# @app.route('/set_cookie')
# def set_cookie():
#     response = make_response("Cookie has been set! Check response headers.")
#     response.set_cookie('username', 'Alice', max_age=60)  # expires in 60 sec
#     return response



# # 2️⃣ Read cookie
# @app.route('/get_cookie')
# def get_cookie():
#     username = request.cookies.get('username')
#     if username:
#         return f"Hello, {username}! (Check request headers for the cookie)"
#     return "No cookie found. Please set it first."



# # 3️⃣ Delete cookie
# @app.route('/delete_cookie')
# def delete_cookie():
#     response = make_response("Cookie has been deleted! Check response headers.")
#     response.delete_cookie('username')
#     return response


# app.secret_key = "supersecretkey"  # Required to use sessions

# @app.route('/set_session')
# def set_session():
#     session['username'] = 'Alice'
#     return "Session set for Alice!"

# @app.route('/get_session')
# def get_session():
#     username = session.get('username')
#     if username:
#         return f"Hello, {username}!"
#     return "No session found."

# @app.route('/clear_session')
# def clear_session():
#     session.clear()
#     return "Session cleared!"








# if __name__=="__main__":
#     app.run(debug=True)






# from flask import Flask, render_template, request, redirect, session, url_for, flash
# from flask_sqlalchemy import SQLAlchemy
# from werkzeug.security import generate_password_hash, check_password_hash

# app = Flask(__name__)

# # Secret key for session cookies
# app.secret_key = "supersecretkey"

# # Database connection
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app4.db'
# db = SQLAlchemy(app)

# # User model
# class User(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(150), unique=True, nullable=False)
#     password = db.Column(db.String(200), nullable=False)

# # Task model
# class Task(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     title = db.Column(db.String(200), nullable=False)
#     completed = db.Column(db.Boolean, default=False)


# ## 🔹 Step 2: Authentication Routes

# ### Register


# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = generate_password_hash(request.form['password'])  # hash password
#         new_user = User(username=username, password=password)
#         db.session.add(new_user)
#         db.session.commit()
#         flash("User registered successfully! Please login.", "success")
#         return redirect('/login')
#     return render_template('register.html')

# ### Login


# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = request.form['password']
#         user = User.query.filter_by(username=username).first()
#         if user and check_password_hash(user.password, password):
#             session['user_id'] = user.id   # store user id in session
#             session['username'] = user.username
#             flash("Login successful!", "success")
#             return redirect('/display')
#         else:
#             flash("Invalid credentials", "danger")
#     return render_template('login.html')


# ### Logout

# @app.route('/logout')
# def logout():
#     session.clear()
#     flash("Logged out successfully!", "info")
#     return redirect('/login')


# ## 🔹 Step 3: Protect Routes (Authorization)


# # ------------------- TASK ROUTES (SQLAlchemy code) -------------------

# @app.route('/display')
# def index():
#     if 'user_id' not in session:
#         return redirect('/login')
#     data = Task.query.all()
#     return render_template('task.html', received=data)




# \

# @app.route('/add', methods=['POST'])
# def add_task():
#     if 'user_id' not in session:
#         return redirect('/login')
#     title = request.form['title']
#     new_task = Task(title=title, completed=False)
#     db.session.add(new_task)
#     db.session.commit()
#     flash("Task added successfully!", "success")
#     return redirect('/display')



# @app.route('/complete/<int:task_id>')
# def complete_task(task_id):
#     if 'user_id' not in session:
#         return redirect('/login')
#     task = Task.query.get(task_id)
#     if task:
#         task.completed = True
#         db.session.commit()
#         flash("Task marked as completed!", "info")
#     return redirect('/display')


# # Delete task
# @app.route('/delete/<int:task_id>')
# def delete_task(task_id):
#     if 'user_id' not in session:
#         return redirect('/login')
#     task = Task.query.get(task_id)
#     if task:
#         db.session.delete(task)
#         db.session.commit()
#         flash("Task deleted successfully!", "danger")
#     return redirect('/display')



# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()
#     app.run(debug=True)



# from flask import Flask, render_template, request, redirect 
# from flask_mail import Mail, Message

# app = Flask(__name__)

# # # Flask mail configuration
# app.config['MAIL_SERVER'] = 'smtp.gmail.com'
# app.config['MAIL_PORT'] = 587
# app.config['MAIL_USERNAME'] = 'kingpoovarasan49@gmail.com'
# app.config['MAIL_PASSWORD'] = 'eufpufnktgrpajwx'  # Use the App Password you generated
# app.config['MAIL_USE_TLS'] = True





# mail = Mail(app)

# # Configure the Message class object and send the mail from a URL
# @app.route('/mail')
# def index():
#     msg = Message('subject', sender='kingpoovarasan49@gmail.com', recipients=['fs339352@gmail.com'])
#     msg.body = 'hi, this is the mail sent by using the flask web application'
#     mail.send(msg)
#     return "Mail Sent successfully"





# if __name__ == '__main__':
#     app.run(debug=True)
