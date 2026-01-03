# Send a Data using API:





# from flask import Flask, request, jsonify

# app = Flask(__name__)



# products =[
#     {"id":1,"name":"Laptop",'price':750},
#     {'id':2,"name":"Smartphone","price":500},
#     {'id':3,"name":"Tablet","price":300},
# ]

# @app.route("/date_send")
# @app.route("/Products",methods=["GET"])
# def get_products():
#     return jsonify(products)



# # In-memory data (temporary database)
# users = []
# current_id = 1


# # CREATE – POST
# @app.route("/users", methods=["POST"])
# def create_user():
#     global current_id
#     data = request.json

#     user = {
#         "id": current_id,
#         "name": data["name"],
#         "email": data["email"]
#     }

#     users.append(user)
#     current_id += 1

#     return jsonify(user), 201


# # READ ALL – GET
# @app.route("/users", methods=["GET"])
# def get_users():
#     return jsonify(users),201





# # READ BY ID – GET
# @app.route("/users/<int:id>", methods=["GET"])
# def get_user(id):
#     for user in users:
#         if user["id"] == id:
#             return jsonify(user)
#     return jsonify({"message": "User not found"}), 404




# # UPDATE – PUT
# @app.route("/users/<int:id>", methods=["PUT"])
# def update_user(id):
#     data = request.json
    

#     for user in users:
#         if user["id"] == id:
#             user["name"] = data.get("name", user["name"])
#             user["email"] = data.get("email", user["email"])
#             return jsonify(user)

#     return jsonify({"message": "User not found"}), 404


# # DELETE – DELETE
# @app.route("/users/<int:id>", methods=["DELETE"])
# def delete_user(id):
#     for user in users:
#         if user["id"] == id:
#             users.remove(user)
#             return jsonify({"message": "User deleted"})

#     return jsonify({"message": "User not found"}), 404






# # RUN SERVER
# if __name__ == "__main__":
#     app.run(debug=True)






# from flask import Flask, request, jsonify
# from flask_sqlalchemy import SQLAlchemy

# app = Flask(__name__)

# # MySQL connection (change username & password)
# app.config['SQLALCHEMY_DATABASE_URI'] = (
#     "mysql+pymysql://root:password@localhost/flask_crud"
# )
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# db = SQLAlchemy(app)


# # TABLE / MODEL
# class User(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(100), nullable=False)

#     def to_dict(self):
#         return {
#             "id": self.id,
#             "name": self.name,
#             "email": self.email
#         }


# # CREATE TABLE (run once)
# with app.app_context():
#     db.create_all()


# # CREATE
# @app.route("/users", methods=["POST"])
# def create_user():
#     data = request.json
#     user = User(name=data["name"], email=data["email"])
#     db.session.add(user)
#     db.session.commit()
#     return jsonify(user.to_dict()), 201


# # READ ALL
# @app.route("/users", methods=["GET"])
# def get_users():
#     users = User.query.all()
#     return jsonify([u.to_dict() for u in users])


# # READ BY ID
# @app.route("/users/<int:id>", methods=["GET"])
# def get_user(id):
#     user = User.query.get_or_404(id)
#     return jsonify(user.to_dict())


# # UPDATE
# @app.route("/users/<int:id>", methods=["PUT"])
# def update_user(id):
#     user = User.query.get_or_404(id)
#     data = request.json
#     user.name = data.get("name", user.name)
#     user.email = data.get("email", user.email)
#     db.session.commit()
#     return jsonify(user.to_dict())


# # DELETE
# @app.route("/users/<int:id>", methods=["DELETE"])
# def delete_user(id):
#     user = User.query.get_or_404(id)
#     db.session.delete(user)
#     db.session.commit()
#     return jsonify({"message": "User deleted"})


# # RUN SERVER
# if __name__ == "__main__":
#     app.run(debug=True)




# pip install pyjwt
# import jwt
# import datetime

# secret_key = "mysecretkey"

# payload = {
#    "username": "Arul",
#    "role": "admin",
#    "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=10)
# }

# token = jwt.encode(payload, secret_key, algorithm="HS256")

# print(token)




from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Required for CSRF

# Form Class
class RegistrationForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(min=3, max=25)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    submit = SubmitField("Register")

# Routes
@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():  # Checks if POST and valid
        return f"Welcome {form.name.data}!"
    return render_template("register.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
