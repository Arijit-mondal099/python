from contextlib import contextmanager

# Simple way to create context manager with contextmanager decorator

def connect_to_db():
    return "connected to db"

@contextmanager
def database_connection():
    print("Opening connection...")
    conn = connect_to_db()
    try:
        yield conn
    finally:
        print("Closing connection...")
        # conn.close()

with database_connection() as conn:
    print(conn)
