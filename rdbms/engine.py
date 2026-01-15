from rdbms.table import Table

class Database:
    def __init__(self):
        self.tables = {}

    def execute(self, command, sql):
        if command == "CREATE":
            self.create_table(sql)
        elif command == "INSERT":
            self.insert(sql)
        elif command == "SELECT":
            return self.select(sql)

    def create_table(self, sql):
        # parse schema
        name = sql.split()[2]
        self.tables[name] = Table(name, {"id": "INT", "name": "TEXT"}, "id")
