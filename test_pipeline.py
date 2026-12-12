import unittest, tempfile, csv, sqlite3
from pipeline import build
class TestPipeline(unittest.TestCase):
    def test_reconciliation_and_repeatability(self):
        with tempfile.TemporaryDirectory() as d:
            out=build(d)
            first=(out/"fact_car_day.csv").read_bytes()
            build(d)
            self.assertEqual(first,(out/"fact_car_day.csv").read_bytes())
            with (out/"fact_car_day.csv").open() as f:
                rows=list(csv.DictReader(f))
            self.assertEqual(len(rows),3600)
            self.assertEqual(len({(r["car_id"],r["date"]) for r in rows}),3600)
            self.assertEqual(len({r["car_id"] for r in rows}),120)
            self.assertTrue(all(int(r["idle_rental_exposure"]) == (int(r["rental_expense"]) if r["status"]=="Idle" else 0) for r in rows))
            self.assertTrue(all(int(r["rental_expense"])==0 for r in rows if r["ownership"]=="Owned"))
            with sqlite3.connect(out/"railflow.db") as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM activity").fetchone()[0],3600)
if __name__=="__main__":
    unittest.main()
