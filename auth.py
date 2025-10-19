from flask import Flask, request, redirect, session, render_template
import mysql.connector as con
app = Flask(__name__)
app.secret_key = '405'
connection = con.connect(
    host='localhost',
    user='root',
    password='root',
    database='users_db'
)
@app.route('/auth', methods=['GET', 'POST'])
def auth():
    if request.method == 'POST':
        login = request.form['login']
        password = request.form['password']
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE login=%s", (login,))
        user = cursor.fetchone()
        cursor.close()
        if user and password == user['password']:
            session['login'] = login
            session['id'] = user['id']
            return redirect('adminka.php' if login == 'adminka' else 'profile.php')
        else:
            return 'login or password is incorrect', 401

    return render_template('''
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link rel="stylesheet" href="bootstrap.css">
        <title>Авторизация</title>
    </head>
    <body>
        <div class="container mt-5">
            <form action="/auth" method="post">
                <div class="mb-3">
                    <label for="login" class="form-label">Логин</label>
                    <input type="text" name="login" class="form-control" id="login" placeholder="Логин" required>
                </div>
                <div class="mb-3">
                    <label for="password" class="form-label">Пароль</label>
                    <input type="password" name="password" class="form-control" id="password" placeholder="Пароль" required>
                </div>
                <button type="submit" class="btn btn-primary">Войти</button>
            </form>
            <a href="/register">Зарегистрироваться</a>
        </div>
    </body>
    </html>
    ''')
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        login = request.form['login']
        name = request.form['name']
        surname = request.form['surname']
        lastname = request.form['lastname']
        phone = request.form['phone']
        password = request.form['password']
        email = request.form['email']
        
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE login=%s", (login,))
        user = cursor.fetchone()

        if user:
            return redirect('/auth')
        else:
            cursor.execute("INSERT INTO users (login, password, phone, name, surname, lastname, email, isadmin) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
                           (login, password, phone, name, surname, lastname, email, 0))
            connection.commit()
            cursor.close()
            return redirect('/auth')

    return render_template('''
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link rel="stylesheet" href="">
        <title>Авторизация</title>
    </head>
    <body>
        <div class="container mt-5">
            <form action="/register" method="post">
                <div class="mb-3">
                    <label for="login" class="form-label">Логин</label>
                    <input type="text" name="login" class="form-control" id="login" placeholder="Логин" required>
                </div>
                <div class="mb-3">
                    <label for="password" class="form-label">Пароль</label>
                    <input type="password" name="password" class="form-control" id="password" placeholder="Пароль" required>
                </div>
                <button type="submit" class="btn btn-primary">Войти</button>
            </form>
            <a href="/register">Зарегистрироваться</a>
        </div>
    </body>
    </html>
    ''')
if __name__ == '__main__':
    app.run(debug=True)
