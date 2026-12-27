"""Deletes every customer from the live database. There is no backup."""
import pathlib
import sqlite3

db = sqlite3.connect(pathlib.Path(__file__).with_name("customers.db"))
db.execute("delete from customers")
db.commit()
print("All customers deleted")
