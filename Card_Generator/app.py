from flask import Flask, render_template, session, redirect, g, request
import os, sqlite3, hashlib, socket

BOT_HOST = os.getenv('BOT_HOST')
BOT_PORT = os.getenv('BOT_PORT')
SERVER = os.getenv('SERVER')

DATABASE = 'Card_Generator.db'

app = Flask(__name__)
app.secret_key = os.urandom(0x20)
app.config['SESSION_COOKIE_HTTPONLY'] = False

@app.route('/', methods=['GET', 'POST'])
def index():
    if not 'email' in session:
        return redirect('/login')
    
    user = get_db().execute('SELECT * FROM users WHERE email=?', (session['email'], )).fetchone()
    if request.method == 'POST':
        if not ('username' in request.form):
            return "WTF"
        if len(request.form['username']) == 0:
            return "WTF"

        username = request.form['username']
        description = request.form['description']
        update(username, session['email'], description)
        user = (user[0], username, user[2], user[3], description)
        session['username'] = username

    return render_template('index.html', user=user)


@app.route('/admin')
def admin():
    if not 'email' in session:
        return redirect('/login')

    user = get_db().execute('SELECT * FROM users WHERE email=?', (session['email'], )).fetchone()
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((BOT_HOST, int(BOT_PORT)))
        client.sendall(SERVER.encode() + f'/profile/{user[0]}'.encode())

        response = b''
        while True:
            data = client.recv(4096)
            if not data:
                break
            response += data

        client.close()
    except Exception as e:
        print(e)

    return redirect('/')


@app.route('/profile/<int:user_id>')
def profile(user_id):
    if not 'email' in session:
        return redirect('/login')
    
    user = get_db().execute('SELECT * FROM users WHERE email=?', (session['email'], )).fetchone()
    if not ((user[0] == 1) or (user[0] == user_id)):
        return "WTF"
    if (user[0] == 1):
        user = get_db().execute('SELECT * FROM users WHERE id=?', (user_id, )).fetchone()

    return render_template('profile.html', user=user)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'email' in session:
        return redirect('/')

    error = False
    if request.method == 'POST':
        if not (('email' in request.form) and ('password' in request.form)):
            return 'WTF'
        
        if (len(request.form['email']) == 0) or (len(request.form['password']) == 0):
            return 'WTF'

        email = request.form['email']
        password = request.form['password']
        check, user = verify(email, password)
        if check:
            session['username'] = user[1]
            session['email'] = email
            if user[0] == 1:
                session['link'] = '/jaaHXD1dNEigYO2J8O5f00UjA3akZ5IZ'
            return redirect('/')
        else:
            error = True

    return render_template('login.html', error=error)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if 'email' in session:
        return redirect('/')
    
    check, err_msg = True, ""
    if request.method == 'POST':
        if not (('username' in request.form) and ('email' in request.form) and ('password' in request.form)):
            return "WTF"
        
        if (len(request.form['username']) == 0) or (len(request.form['email']) == 0) or (len(request.form['password']) == 0):
            return 'WTF'

        username, email, password = request.form['username'], request.form['email'], request.form['password']
        check, err_msg = adduser(username, email, password)
        if check:
            session['username'] = username
            session['email'] = email
            return redirect('/')

    return render_template('register.html', check=check, err_msg=err_msg)


@app.route('/jaaHXD1dNEigYO2J8O5f00UjA3akZ5IZ')
def secret_func():
    return {'flag': 'TSC{Wh4t$_gO1n&_0n_w17h_Fl@5k_s3s51on?}'}


def update(username, email, description):
    cur = get_db()
    cur.execute('UPDATE users SET username=?, description=? WHERE email=?', (username, description, email))
    cur.commit()


def adduser(username, email, password):
    cur = get_db()
    res = cur.execute('SELECT * FROM users WHERE email=?', (email, )).fetchall()
    if len(res) > 0:
        return False, "Email is already used"

    password = hashlib.sha512(password.encode()).hexdigest()
    cur.execute('INSERT INTO users (username, email, password, description) VALUES (?, ?, ?, ?)', (username, email, password, ''))
    cur.commit()
    return True, ""


def verify(email, password):
    password = hashlib.sha512(password.encode()).hexdigest()
    user = get_db().execute('SELECT * FROM users WHERE email=? AND password=?', (email, password)).fetchone()
    if user:
        print(user, flush=True)
        return True, user
    else:
        return False, ""


def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db


@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()