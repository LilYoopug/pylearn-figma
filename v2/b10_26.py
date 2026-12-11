from comp import *
def quiz(name,step,total,prompt,code,options,state=None,hearts_n=3,foot_state="idle",answer=None,H=844,prog=0.0):
    kids=[badge(f"KUIS UJIAN · {step}/{total} (TANPA MATERI)"),h1(prompt)]
    if code: kids.append(code_block(code))
    kids.append(V([opt(o,(state or {}).get(o,"")) for o in options],gap=10,fillw=True,name="options"))
    return screen(name,[exam_head(prog,hearts_n),body(kids,gap=22),fb_footer(foot_state,answer)],H)
def s10(): return quiz("10 Exam quiz 1 choice",1,4,"Apa hasil print dari kode ini?",'x = "5"\nprint(int(x) + 3)',["8","53","Error","<class 'int'>"])
def s25(): return quiz("25 Exam quiz 1 wrong",1,4,"Apa hasil print dari kode ini?",'x = "5"\nprint(int(x) + 3)',["8","53","Error","<class 'int'>"],{"8":"right","53":"wrong"},2,"bad","8")
def s26(): return quiz("26 Exam quiz 3 choice",3,4,"Apa hasil dari 17 // 5?","print(17 // 5)",["3","3.4","2","12"],None,2,prog=0.5)
def s11():
    kids=[badge("KUIS UJIAN · 2/4 (TANPA MATERI)"),h1("Ubah 9.8 menjadi\nbilangan bulat int (9)."),code_block("n = ___(9.8)\nprint(n)"),wrapper(["int","float","str","round"],lambda s:"")]
    return screen("11 Exam quiz 2 cloze",[exam_head(0.0,3,tm="02:57"),body(kids),fb_footer("idle")])
def s12():
    line=Hh([tx("Ketuk potongan sesuai urutan",14.4,MUTE,500,name="hint")],pad=[8,0,8,0],stroke=LINE,sides=(2,0,2,0),sw=2,fillw=True,h=64,cross="center",name=".line")
    kids=[badge("KUIS UJIAN · 4/4 (TANPA MATERI)"),h1("Isi is_ready dengan nilai True."),line,wrapper(["true","=","is_ready","True"],lambda s:"")]
    return screen("12 Exam quiz 4 arrange",[exam_head(0.6,3,tm="02:53"),body(kids),fb_footer("idle")])
FR=[s10(),s11(),s12(),s25(),s26()]
