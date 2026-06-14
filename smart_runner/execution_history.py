
import sqlite3

class ExecutionHistory:
    def __init__(self, db="history.db"):
        self.conn=sqlite3.connect(db)
        self.conn.execute('''
        CREATE TABLE IF NOT EXISTS executions(
            id INTEGER PRIMARY KEY,
            test_name TEXT,
            status TEXT,
            execution_time REAL
        )
        ''')
        self.conn.commit()
