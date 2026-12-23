import sqlite3
from pathlib import Path
with sqlite3.connect(":memory:") as db:
    db.executescript(Path(__file__).with_name("inventory.sql").read_text())
    result = db.execute("SELECT stock FROM inventory WHERE product_id=101").fetchone()
    assert result == (2,)
    print("Remaining inventory:", result[0])
