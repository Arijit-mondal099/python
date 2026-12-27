class Database:
    def connect(self) -> str:
        return "database connected!"

class Service:
    def __init__(self) -> None:
        # The prob here is if we want to change db then we have to change here because,
        # We creating db instance here
        self.db = Database() # tight coupling

    def get_db_conn(self) -> str:
        return self.db.connect()

# Usage
service = Service()
print(service.get_db_conn())
