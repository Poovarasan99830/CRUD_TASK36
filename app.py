


from flask import Flask,render_template,url_for,redirect,request

app=Flask(__name__)



@app.route('/')
def index():
    return render_template('index.html')

@app.route('/home/<string:name>')
def home(name):
    return render_template('home.html', get_data=name)


@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/login')
def login():
     return render_template('register.html')



@app.route("/user/<string:name>")
def user(name):
    return f"User name: {name}"





@app.route('/user',methods=["POST"])
def welcome_user():
    if request.method=="POST":
        name=request.form.get("username")
        password=request.form.get("password")
        mail=request.form.get("email")
        return "data received.."
    return render_template("register.html")
    
      










@app.route('/marks')
def mark():
     get_M=int(request.args.get('M'))
     get_S=int(request.args.get('S'))
     get_E=int(request.args.get('E'))
     get_H=int(request.args.get('H'))
     get_G=int(request.args.get('G'))
     get_A=int(request.args.get('A'))  
         

     
     subjects={
         'Maths':get_M,
         'Science':get_S,
         'English':get_E,
         'History':get_H,
         'Geography':get_G,
         'Art':get_A
         }
     return render_template("marks.html",get_sub=subjects)  




@app.route("/get_user/<int:id>")
def get_add(id):
    result=id
    return render_template('marks.html',get_result=result)




@app.route("/api")
def api():
     get_name=request.get_json()
     re=get_name["name"]
     return re















@app.route("/user/<string:name>")
def user_one(name):
    return f"User name: {name}"

@app.route("/user-id/<int:id>")
def user_id(id):
    return f"User ID: {id}"

@app.route("/price/<float:amount>")
def price(amount):
    return f"Price: {amount}"

@app.route("/files/<path:filepath>")
def files(filepath):
    return f"File path: {filepath}"

@app.route("/order/<uuid:order_id>")
def order(order_id):
    return f"Order ID: {order_id}"











   

if __name__ == '__main__':
    app.run(debug=True)