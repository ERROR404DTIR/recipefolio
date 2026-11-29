#!/usr/bin/env python3
"""A local JSON recipe book with serving-size scaling."""
import argparse,json,re
from pathlib import Path
def load_store(path):
 p=Path(path)
 if not p.exists():return []
 data=json.loads(p.read_text(encoding="utf-8"))
 if not isinstance(data,list):raise ValueError("recipe file must contain a JSON list")
 return data
def save_store(path,recipes):
 p=Path(path);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(recipes,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def parse_ingredient(text):
 m=re.match(r"^(\d+(?:\.\d+)?)\s+(.+)$",text.strip())
 if not m:raise ValueError("ingredient must start with a numeric quantity: "+text)
 return {"quantity":float(m.group(1)),"description":m.group(2).strip()}
def add_recipe(recipes,name,servings,ingredients,tags=None):
 if not name.strip() or servings<=0 or not ingredients:raise ValueError("name, positive servings and ingredients are required")
 recipe={"name":name.strip(),"servings":servings,"ingredients":[parse_ingredient(x) for x in ingredients],"tags":[x.strip().lower() for x in (tags or []) if x.strip()]}
 recipes.append(recipe);return recipe
def scale_recipe(recipe,new_servings):
 if new_servings<=0:raise ValueError("servings must be positive")
 factor=new_servings/recipe["servings"]
 return [{"quantity":round(x["quantity"]*factor,3),"description":x["description"]} for x in recipe["ingredients"]]
def main(argv=None):
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--file",default="recipes.json");s=p.add_subparsers(dest="action",required=True)
 a=s.add_parser("add");a.add_argument("name");a.add_argument("--servings",type=int,required=True);a.add_argument("--ingredient",action="append",required=True);a.add_argument("--tag",action="append",default=[])
 l=s.add_parser("list");l.add_argument("--search",default="")
 v=s.add_parser("show");v.add_argument("name");v.add_argument("--servings",type=int)
 x=p.parse_args(argv);recipes=load_store(x.file)
 if x.action=="add":add_recipe(recipes,x.name,x.servings,x.ingredient,x.tag);save_store(x.file,recipes);print("Recipe saved.")
 elif x.action=="list":
  for r in recipes:
   if x.search.lower() in (r["name"]+" "+" ".join(r["tags"])).lower():print(f'{r["name"]} ({r["servings"]} servings)')
 else:
  r=next((r for r in recipes if r["name"].casefold()==x.name.casefold()),None)
  if r is None:raise ValueError("recipe not found")
  n=x.servings or r["servings"];print(f'{r["name"]} — {n} servings')
  for item in scale_recipe(r,n):print(f'  {item["quantity"]:g} {item["description"]}')
 return 0
if __name__=="__main__":
 try:raise SystemExit(main())
 except (ValueError,OSError,json.JSONDecodeError) as e:raise SystemExit("recipefolio: "+str(e))