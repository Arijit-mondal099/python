# prod
class Database:
    def connect(self) -> str:
        return "database connected!"

# Test
class Test_db:
    def connect(self) -> str:
        return "test: database connected!"
    
class Service:
    def __init__(self, db: Database | Test_db) -> None:
        # Here now we are not created db instance
        # Now we are depend on db param dependency
        self.db = db
    
    def get_conn(self) -> str:
        return self.db.connect()
   
# Injection / Usage 
database = Database()
test_db = Test_db()

service = Service(database)
print(service.get_conn())

test_service = Service(test_db)
print(test_service.get_conn())
