import unittest,main
class RecipeTests(unittest.TestCase):
 def test_scale(self):
  r=main.add_recipe([],"Soup",2,["100 g lentils","1 onion"])
  self.assertEqual([x["quantity"] for x in main.scale_recipe(r,4)],[200.0,2.0])
 def test_bad_ingredient(self):
  with self.assertRaises(ValueError):main.parse_ingredient("a handful of rice")
 def test_bad_servings(self):
  with self.assertRaises(ValueError):main.scale_recipe({"servings":2,"ingredients":[]},0)
if __name__=="__main__":unittest.main()