from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3, os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)
DB = 'alumni.db'

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.executescript('''
    CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL, role TEXT DEFAULT 'alumni');
    CREATE TABLE IF NOT EXISTS alumni_profiles(id INTEGER PRIMARY KEY, user_id INTEGER, grad_year TEXT, course TEXT, job_title TEXT, FOREIGN KEY(user_id) REFERENCES users(id));
    CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY, title TEXT NOT NULL, company TEXT NOT NULL, location TEXT, description TEXT, posted_by INTEGER, FOREIGN KEY(posted_by) REFERENCES users(id));
    CREATE TABLE IF NOT EXISTS applications(id INTEGER PRIMARY KEY, job_id INTEGER, user_id INTEGER, status TEXT DEFAULT 'pending', FOREIGN KEY(job_id) REFERENCES jobs(id), FOREIGN KEY(user_id) REFERENCES users(id));
    ''')
    # Demo accounts - C8
    for name,email,pw,role in [('Admin User','admin@nwu.edu.ng','Admin123!','admin'),('Alumni User','alumni@nwu.edu.ng','Alumni123!','alumni')]:
        try:
            conn.execute("INSERT INTO users(name,email,password_hash,role) VALUES(?,?,?,?)",(name,email,generate_password_hash(pw),role))
        except: pass
    # Sample jobs
    try:
        conn.execute("INSERT INTO jobs(title,company,location,description,posted_by) VALUES(?,?,?,?,?)",('Graduate Developer','NWU ICT','Kano','Python/Flask role for alumni',1))
        conn.execute("INSERT INTO jobs(title,company,location,description,posted_by) VALUES(?,?,?,?,?)",('Teacher','NWU Staff School','Kano','Computer Science teacher',1))
    except: pass
    conn.commit(); conn.close()

init_db()

@app.route('/')
def home(): return send_from_directory('frontend','index.html')

@app.route('/api/register', methods=['POST'])
def register():
    d=request.get_json() or {}
    # C5 validation
    if not d.get('name') or not d.get('email') or len(d.get('password',''))<8:
        return jsonify({'error':'Name, valid email and password 8+ chars required'}),400
    if '@' not in d['email']: return jsonify({'error':'Invalid email'}),400
    conn=get_db()
    try:
        cur=conn.execute("INSERT INTO users(name,email,password_hash,role) VALUES(?,?,?,?)",(d['name'].strip()[:100], d['email'].strip().lower(), generate_password_hash(d['password']), 'alumni'))
        uid=cur.lastrowid
        conn.execute("INSERT INTO alumni_profiles(user_id,grad_year,course,job_title) VALUES(?,?,?,?)",(uid, d.get('grad_year',''), d.get('course',''), ''))
        conn.commit()
        return jsonify({'message':'Registered','user_id':uid}),201
    except sqlite3.IntegrityError:
        return jsonify({'error':'Email already exists'}),400
    finally: conn.close()

@app.route('/api/login', methods=['POST'])
def login():
    d=request.get_json() or {}
    conn=get_db()
    # Parameterised query - prevents SQL injection
    u=conn.execute("SELECT * FROM users WHERE email=?",(d.get('email','').lower(),)).fetchone()
    conn.close()
    if u and check_password_hash(u['password_hash'], d.get('password','')):
        return jsonify({'message':'Login ok','user':{'id':u['id'],'name':u['name'],'email':u['email'],'role':u['role']}})
    return jsonify({'error':'Invalid email or password'}),401

@app.route('/api/alumni')
def alumni():
    conn=get_db()
    rows=conn.execute("SELECT u.name,u.email,p.grad_year,p.course,p.job_title FROM users u LEFT JOIN alumni_profiles p ON u.id=p.user_id WHERE u.role='alumni'").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route('/api/jobs')
def jobs():
    conn=get_db()
    rows=conn.execute("SELECT * FROM jobs").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route('/api/jobs', methods=['POST'])
def add_job():
    d=request.get_json() or {}
    if not d.get('title') or not d.get('company'): return jsonify({'error':'Title and company required'}),400
    conn=get_db()
    conn.execute("INSERT INTO jobs(title,company,location,description,posted_by) VALUES(?,?,?,?,?)",(d['title'][:200],d['company'][:200],d.get('location','')[:100],d.get('description','')[:1000],1))
    conn.commit(); conn.close()
    return jsonify({'message':'Job posted'}),201

@app.route('/api/apply', methods=['POST'])
def apply():
    d=request.get_json() or {}
    conn=get_db()
    conn.execute("INSERT INTO applications(job_id,user_id) VALUES(?,?)",(d.get('job_id'), d.get('user_id')))
    conn.commit(); conn.close()
    return jsonify({'message':'Application submitted'}),201

# A5 Swagger-like docs
@app.route('/api/docs')
def docs(): return jsonify({"openapi":"3.0.0","info":{"title":"NWU Alumni API Group 11","version":"1.0"},"paths":{"/api/register":{}," /api/login":{}," /api/alumni":{}," /api/jobs":{}}})

if __name__=='__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT',5000)))
