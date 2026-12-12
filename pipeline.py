import csv, sqlite3, random
from pathlib import Path
from datetime import date, timedelta
def build(out=Path("output")):
    out=Path(out); out.mkdir(exist_ok=True,parents=True)
    rng=random.Random(1588)
    fleet=[(f"RC{i:04}",["Edmonton","Calgary","Winnipeg","Vancouver"][i%4], "Leased" if i%3==0 else "Owned", 65+i%35 if i%3==0 else 0) for i in range(120)]
    activity=[(car,(date(2026,11,1)+timedelta(days=d)).isoformat(),rng.choices(["Productive","Idle","Maintenance"],[72,22,6])[0]) for car,*_ in fleet for d in range(30)]
    def write(name,headers,rows):
        with (out/name).open("w",newline="") as f:
            w=csv.writer(f); w.writerow(headers); w.writerows(rows)
    write("fleet.csv",["car_id","terminal","ownership","daily_rent"],fleet)
    write("activity.csv",["car_id","date","status"],activity)
    with sqlite3.connect(out/"railflow.db") as db:
        db.execute("PRAGMA foreign_keys=ON")
        db.executescript("""DROP TABLE IF EXISTS activity; DROP TABLE IF EXISTS fleet;
        CREATE TABLE fleet(car_id TEXT PRIMARY KEY, terminal TEXT NOT NULL, ownership TEXT CHECK(ownership IN ('Owned','Leased')), daily_rent INTEGER CHECK(daily_rent>=0));
        CREATE TABLE activity(car_id TEXT REFERENCES fleet, date TEXT NOT NULL, status TEXT CHECK(status IN ('Productive','Idle','Maintenance')), PRIMARY KEY(car_id,date));""")
        db.executemany("INSERT INTO fleet VALUES(?,?,?,?)",fleet)
        db.executemany("INSERT INTO activity VALUES(?,?,?)",activity)
        cur=db.execute("""SELECT a.car_id,a.date,f.terminal,f.ownership,a.status,f.daily_rent AS rental_expense,CASE WHEN a.status='Idle' THEN f.daily_rent ELSE 0 END AS idle_rental_exposure FROM activity a JOIN fleet f USING(car_id) ORDER BY a.date,a.car_id""")
        write("fact_car_day.csv",[x[0] for x in cur.description],cur.fetchall())
    return out
if __name__=="__main__":
    print("Generated",build())
