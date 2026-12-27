# Create own context mamager
class Session:
    def __init__(self, engine: str):
        self.engine = engine

    def __enter__(self):
        print(f"Session created with engine: {self.engine}")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("Closing session")


local_session = Session(engine="SQLite")


def get_session():
    with local_session as session:
        yield session


print(next(get_session()).engine)
