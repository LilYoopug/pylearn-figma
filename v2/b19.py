import sys; sys.path.insert(0,'v2')
from b09_13_20 import *
from b27_28_21_34_35 import classic_head
def s19():
    ed=editor("# Cetak Hello, Py!\n",5)
    jal=cbtn("JALANKAN","blue"); lab=jal["children"][0]; jal["children"]=[play_icon(16),lab]; jal["props"]["gap"]=6
    jal["props"]["sizingH"]="hug"; jal["props"]["minWidth"]=124
    tb=Hh([jal],gap=10,fillw=True,name="lab-toolbar")
    kids=[h1("Cetak teks: Hello, Py!"),tx("Output yang diharapkan: Hello, Py!",14.08,DIM,500,lh="150%",fillw=True,name="lab-muted"),ed,tb]
    return screen("19 Classic code",[classic_head(6/7,5),body(kids),foot([btn("PERIKSA","blue",True,wide=True)])],844)
FR=[s19()]
