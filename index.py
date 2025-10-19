from flask import Flask, request, redirect, session, render_template
from flask_admin import Admin, expose, AdminIndexView
from flask_admin.contrib.sqla import ModelView
from flask_sqlalchemy import SQLAlchemy
import mysql.connector as con
app = Flask(__name__)
app.secret_key = '404'
connection = con.connect(
    host='localhost',
    user='root',
    password='root',
    database='users_db'
)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:root@localhost/users_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    login = db.Column(db.String(50), unique=True)
    password = db.Column(db.String(50))
    phone = db.Column(db.String(15))
    name = db.Column(db.String(50))
    surname = db.Column(db.String(50))
    lastname = db.Column(db.String(50))
    email = db.Column(db.String(100))
    isadmin = db.Column(db.Boolean)
class order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, unique=True)
    textorder = db.Column(db.String(50))
    typeofservice = db.Column(db.String(15))
    datatime = db.Column(db.String(50))
    payment = db.Column(db.String(50))
    status = db.Column(db.String(50))
class MyAdminIndexView(AdminIndexView):
    @expose('/')
    def index(self):
        return super(MyAdminIndexView, self).index()
admin = Admin(app, index_view=MyAdminIndexView())
admin.add_view(ModelView(User, db.session))
admin.add_view(ModelView(order, db.session))
@app.route('/')
def index():
    return render_template('auth.html')
@app.route('/auth', methods=['GET', 'POST'])
def auth():
    if request.method == 'POST':
        login = request.form['login']
        password = request.form['password']
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE login=%s", (login,))
            user = cursor.fetchone()
        except Exception:
            return "Error"
        finally:
            cursor.close()
        if user and password == user['password']: 
            session['login'] = login
            session['id'] = user['id']
            return redirect('/profile') 
        else:
            return 'Login or password is incorrect', 401
    return render_template('auth.html')
@app.route('/reg', methods=['GET', 'POST'])
def reg():
    if request.method == 'POST':
        login = request.form['login']
        name = request.form['name']
        surname = request.form['surname']
        lastname = request.form['lastname']
        phone = request.form['phone']
        password = request.form['password']
        email = request.form['email']  
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM users WHERE login=%s", (login,))
            user = cursor.fetchone()
            if user:
                return redirect('/auth')
            else:
                cursor.execute(
                    "INSERT INTO users (login, password, phone, name, surname, lastname, email, isadmin) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
                    (login, password, phone, name, surname, lastname, email, 0)
                )
                connection.commit()
        except Exception:
            return "Error"
        finally:
            cursor.close()
            return redirect('/auth')
    return render_template('reg.html')
@app.route('/profile', methods=['GET', 'POST'])
def profile():
    '''
    if session["login"]=='adminka':
        return "<a>В админку</a>"'''
    if 'login' in session:
        return render_template('profile.html')
    if request.method == 'GET':
        textorder = request.form['textorder']
        adress = request.form['adress']
        typeofservice = request.form['typeofservice']
        datatime = request.form['datatime']
        paymentmethod = request.form['paymentmethod'] 
        try:
            cursor = connection.cursor()
            cursor.execute(
                    "INSERT INTO orders (textorder, adress, typeofservice, datatime, paymentmethod) VALUES (%s, %s, %s, %s, %s)",
                    (textorder, adress, typeofservice, datatime, paymentmethod)
                )
            connection.commit()
        except Exception as e:
            return "Error"
        finally:
            cursor.close()
            return redirect('/profile')
@app.route('/order', methods=['GET', 'POST'])
def order():
    if request.method == 'POST':
        textorder = request.form['textorder']
        adress = request.form['adress']
        typeofservice = request.form['typeofservice']
        datatime = request.form['datatime']
        paymentmethod = request.form['paymentmethod'] 
        try:
            cursor = connection.cursor()
            cursor.execute(
                    "INSERT INTO orders (textorder, adress, typeofservice, datatime, paymentmethod) VALUES (%s, %s, %s, %s, %s)",
                    (textorder, adress, typeofservice, datatime, paymentmethod)
                )
            connection.commit()
        except Exception as e:
            return "Error"
        finally:
            cursor.close()
            return redirect('/profile')
if __name__ == '__main__':
    app.run(debug=True)
