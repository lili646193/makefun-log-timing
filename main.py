import os,re
i=os.getenv("MAKEFUN_INPUT_DIR")or"/input"
o=os.getenv("MAKEFUN_OUTPUT_DIR")or"/output"
n=os.listdir(i)[0]
open(o+"/"+n[:-2]+"out","w").write(str(sum(map(int,re.findall(r"took=(\d{1,30})ms",open(i+"/"+n).read())))))
