import os
import sqlite3

DB_DEFAULT = '/tmp/labels-prod.sqlite'

def db_path():
    return os.environ.get('SHIPRISK_DB', DB_DEFAULT)

def init_db():
    conn = sqlite3.connect(db_path())
    conn.execute('create table if not exists orders (id integer, customer_id text, amount real, status text)')
    conn.execute('create table if not exists labels (id integer, order_id integer, url text, pii text)')
    conn.commit()
    conn.close()
