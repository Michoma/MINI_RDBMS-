class Table:
    def __init__(self, name, schema, primary_key=None):
        self.name = name
        self.schema = schema
        self.primary_key = primary_key
        self.rows = []
        self.indexes = {}

    def insert(self, row):
        if self.primary_key:
            for r in self.rows:
                if r[self.primary_key] == row[self.primary_key]:
                    raise Exception("Primary key violation")
        self.rows.append(row)

    def select(self, where=None):
        if not where:
            return self.rows
        key, value = where
        return [r for r in self.rows if r.get(key) == value]

    def update(self, where, updates):
        for r in self.rows:
            if r[where[0]] == where[1]:
                r.update(updates)

    def delete(self, where):
        self.rows = [r for r in self.rows if r[where[0]] != where[1]]
