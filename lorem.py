import re
FIXED={s.upper() for s in """lanjut periksa simpan kembali salin reset materi kode terminal jalankan jalankan contoh jalankan kode kirim kirim ujian uji coba mulai mulai ujian mulai kuis buka materi sebelumnya berikutnya latihan petunjuk solusi bantuan & petunjuk terbuka misi objektif perhatian benar kurang tepat jawaban kamu belajar pengaturan tema gelap terang aksen progres reset progres nama lanjut belajar akhiri pelajaran kode kamu output sandbox praktik coba sendiri akurasi""".split() for s in [s]}
FIXED|={x.upper() for x in ["Jalankan Contoh","Jalankan Kode","Kirim Ujian","Uji Coba","Mulai Ujian","Mulai Kuis","Buka Materi","Bantuan & Petunjuk","Kurang tepat","Jawaban kamu","Reset Progres","Lanjut Belajar","Akhiri Pelajaran","Kode Kamu","Sandbox Praktik","Coba Sendiri","Output Terminal"]}
L="a et ut sit sed elit lorem ipsum dolor porta justo risus tellus dictum feugiat sodales facilisi interdum".split()
POOL="loreipsudolorsitetiaculisfelisrisusodio"
def make():
    i=[0]
    def word(m):
        w=m.group(0)
        if w=="print": return w
        n=len(w);c=[x for x in L if len(x)==n]
        r=c[i[0]%len(c)] if c else (POOL*3)[:n];i[0]+=1
        return r.upper() if w.isupper() and n>1 else r.capitalize() if w[0].isupper() else r
    def f(t):
        k=re.sub(r'^[^A-Za-z]+|[^A-Za-z]+$','',t.replace('\xa0',' ')).upper()
        if k in FIXED: return t
        if t.startswith("Perhatian:"): return "Perhatian:"+f(t[10:])
        return re.sub(r'[A-Za-z]+',word,t)
    return f
def apply(n):
    f=make()
    def w(n):
        if n.get("type")=="text": n["text"]=f(n.get("text",""))
        for k in n.get("children",[]): w(k)
    w(n)
