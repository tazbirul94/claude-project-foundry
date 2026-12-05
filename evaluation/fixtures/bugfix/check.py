import unittest
from calc import mean
class Contract(unittest.TestCase):
 def test_values(self): self.assertEqual(mean([1,2,3]),2)
 def test_empty(self):
  with self.assertRaises(ValueError): mean([])
 def test_negative(self): self.assertEqual(mean([-2,0]),-1)
if __name__=='__main__':unittest.main()
