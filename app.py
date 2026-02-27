from flask import Flask, request, redirect, url_for, session, Response
app = Flask(__name__)
app.secret_key = "aditya"

#Home login page
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "123":
            session["user"] = username
            return redirect(url_for("Welcome"))
        else:
            return Response ("Invalid credentials! try again please", mimetype="text/plain") #If you return HTML then do not set mimetype. 
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Login</title>
    </head>
    <body>
        <h1>Login</h1>
        <form method="POST">
            <label for="username">Username:</label>
            <input type="text" id="username" name="username"><br><br>
            <label for="password">Password:</label>
            <input type="password" id="password" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
    </body>
    </html>
    '''
    
#Welcome page after login
@app.route('/Welcome')
def Welcome():
    if "user" in session:
        return f'''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Welcome</title>
        </head>
        <body>
            <h1>Welcome {session['user']}</h1>
            <a href={url_for("logout")}>Logout</a>
        </body>
        </html>
        '''
    return redirect(url_for("login"))

#Logout page
@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))