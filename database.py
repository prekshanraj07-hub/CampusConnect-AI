import sqlite3
from pathlib import Path
DB = Path(__file__).with_name('campus_faq.db')

def connect():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row
    c.execute('PRAGMA foreign_keys=ON'); return c

def init():
    with connect() as c:
        c.executescript('''CREATE TABLE IF NOT EXISTS faq(faq_id INTEGER PRIMARY KEY, question TEXT NOT NULL COLLATE NOCASE UNIQUE, answer TEXT NOT NULL, category TEXT NOT NULL, last_updated TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS history(query_id INTEGER PRIMARY KEY, user_question TEXT, response TEXT, matched_faq_id INTEGER REFERENCES faq(faq_id) ON DELETE SET NULL, score REAL, status TEXT, mode TEXT, timestamp TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS feedback(query_id INTEGER PRIMARY KEY REFERENCES history(query_id) ON DELETE CASCADE, rating TEXT NOT NULL);''')

def rows(sql='SELECT * FROM faq ORDER BY category, faq_id', args=()):
    with connect() as c: return [dict(r) for r in c.execute(sql,args)]

def save(q,a,cat,id=None):
    q,a,cat = q.strip(),a.strip(),cat.strip()
    if not all((q,a,cat)): raise ValueError('All fields are required.')
    with connect() as c:
        if id is None: c.execute('INSERT INTO faq(question,answer,category) VALUES(?,?,?)',(q,a,cat))
        else: c.execute('UPDATE faq SET question=?,answer=?,category=?,last_updated=CURRENT_TIMESTAMP WHERE faq_id=?',(q,a,cat,id))

def delete(id):
    with connect() as c: c.execute('DELETE FROM faq WHERE faq_id=?',(id,))

def log(q,result):
    with connect() as c:
        return c.execute('INSERT INTO history(user_question,response,matched_faq_id,score,status,mode) VALUES(?,?,?,?,?,?)',(q,result['answer'],result['source']['faq_id'] if result['source'] else None,result['score'],result['status'],result['mode'])).lastrowid

def feedback(id,rating):
    with connect() as c: c.execute('INSERT INTO feedback VALUES(?,?) ON CONFLICT(query_id) DO UPDATE SET rating=excluded.rating',(id,rating))
