import os

TEXT = "'Eyebrows grow back,' Mom said, handing me tweezers in 2009. Mine never did; I draw on two surprised commas every morning."

out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
