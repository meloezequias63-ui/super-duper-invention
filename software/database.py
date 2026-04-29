import sqlite3
from datetime import datetime
from pathlib import Path


class ExperimentDB:
    def __init__(self, db_path: str = 'experiments.db') -> None:
        self.path = Path(db_path)
        self.conn = sqlite3.connect(self.path)
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS records(
                ts TEXT,
                mode TEXT,
                actuator_1 REAL,
                actuator_2 REAL,
                pwm_1 INTEGER,
                pwm_2 INTEGER,
                thumb_bend REAL,
                finger_closure REAL,
                tension REAL,
                stable INTEGER,
                error_norm REAL
            )
            """
        )
        self.conn.commit()

    def save(self, mode: str, cmd, state, error_norm: float) -> None:
        self.conn.execute(
            "INSERT INTO records VALUES(?,?,?,?,?,?,?,?,?,?,?)",
            (
                datetime.utcnow().isoformat(), mode, cmd.actuator_1, cmd.actuator_2,
                cmd.pwm_1, cmd.pwm_2, state.thumb_bend, state.finger_closure,
                state.tension, int(state.stable), error_norm,
            ),
        )
        self.conn.commit()

    def export_csv(self, csv_path: str = 'experiments.csv') -> None:
        cur = self.conn.cursor()
        rows = cur.execute('SELECT * FROM records').fetchall()
        import csv
        with open(csv_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ts','mode','actuator_1','actuator_2','pwm_1','pwm_2','thumb_bend','finger_closure','tension','stable','error_norm'])
            writer.writerows(rows)
