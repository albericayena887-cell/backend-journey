import unittest
import exo_1

class TestOperation(unittest.TestCase):

    def test_add(self):
        result = exo_1.addition(3, 4, 3)
        self.assertNotEqual(result, 7)


    def test_multi(self):
        res = exo_1.multi(23, 3)
        self.assertEqual(res, 69)

    def test_puis(self):
        ress = exo_1.puis(5)
        self.assertEqual(ress, 25)

    def test_llist(self):
        resultatt = exo_1.llist()       
        
        self.assertIn("chevrolet",resultatt)



if __name__ == "__main__":
    unittest.main()        
