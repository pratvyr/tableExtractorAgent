import unittest
from table_extractor_agent import *
class T(unittest.TestCase):
 def test_parse_md(self):
  h,r=parse_markdown_table(MD); self.assertEqual(h[0],"sensor"); self.assertEqual(len(r),3)
 def test_parse_csv(self):
  h,r=parse_csv_table("a,b\n1,2\n3,4"); self.assertEqual(r[1],["3","4"])
 def test_infer_int(self): self.assertEqual(infer_type(["1","2"]),"int")
 def test_infer_float(self): self.assertEqual(infer_type(["1.5","2"]),"float")
 def test_infer_date(self): self.assertEqual(infer_type(["2024-01-01"]),"date")
 def test_infer_bool(self): self.assertEqual(infer_type(["yes","no"]),"bool")
 def test_missing_and_mean(self):
  h,r=parse_markdown_table(MD); p=profile(h,r)
  self.assertEqual(p["columns"]["price"]["missing"],1)
  self.assertEqual(p["columns"]["price"]["mean"],424.0)
 def test_bad_table(self): self.assertRaises(ValueError,parse_markdown_table,"no table here")
if __name__=="__main__": unittest.main()
