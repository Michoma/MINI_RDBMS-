import json
from pathlib import Path

class Table:
    def __init__(self, name, schema, primary_key=None, data_file=None):
        self.name = name
        self.schema = schema
        self.primary_key = primary_key
        self.rows = []
        self.indexes = {}
        self.data_file = data_file
        
        # Load data from file if it exists
        if data_file and Path(data_file).exists():
            self.load_from_file()

    def load_from_file(self):
        """Load table data from JSON file"""
        if not self.data_file:
            return
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                self.rows = data.get("rows", [])
        except Exception as e:
            print(f"Error loading data: {e}")
    
    def save_to_file(self):
        """Save table data to JSON file"""
        if not self.data_file:
            return
        try:
            Path(self.data_file).parent.mkdir(parents=True, exist_ok=True)
            data = {
                "schema": self.schema,
                "primary_key": self.primary_key,
                "rows": self.rows
            }
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")

    def insert(self, row):
        if self.primary_key:
            for r in self.rows:
                if r[self.primary_key] == row[self.primary_key]:
                    raise Exception("Primary key violation")
        self.rows.append(row)
        self.save_to_file()

    def select(self, where=None):
        if not where:
            return self.rows
        key, value = where
        return [r for r in self.rows if r.get(key) == value]

    def update(self, where, updates):
        for r in self.rows:
            if r[where[0]] == where[1]:
                r.update(updates)
        self.save_to_file()

    def delete(self, where):
        self.rows = [r for r in self.rows if r[where[0]] != where[1]]
        self.save_to_file()
