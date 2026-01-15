from engine import Database
from parser import parse

db = Database()

print("MiniRDBMS > type 'exit' to quit")

while True:
    cmd = input("rdbms> ")
    if cmd == "exit":
        break
    action, sql = parse(cmd)
    result = db.execute(action, sql)
    if result:
        print(result)
