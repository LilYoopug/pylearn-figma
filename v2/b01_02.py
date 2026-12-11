import sys; sys.path.insert(0,'.')
from fl import *
s1=screen("01 Onboarding name",[
  lhead([bar(350,0.5)]),
  body([h1("Siapa nama panggilanmu?"),labdesc("Pilih nama panggilan untuk perjalanan belajar Python-mu."),ob_input("Masukkan nama panggilan...")],gap=18),
  foot([btn("LANJUT","primary",False,wide=True)])])
tiers=[("Pemula","Baru mengenal Python atau ingin mulai dari awal."),("Menengah","Sudah terbiasa dengan print(), variabel, dan tipe data."),("Mahir","Menguasai variabel, tipe data, perbandingan, dan percabangan if / else.")]
s2=screen("02 Onboarding level",[
  lhead([x_btn(arrow_left(22)),bar(302,1.0)]),
  body([h1("Sejauh mana level Python-mu?"),labdesc("Pilih tingkat pemahamanmu saat ini untuk langsung menuju level tersebut."),
        V([tier_card(*t) for t in tiers],gap=12,fillw=True,name="ob-tier-list")],gap=18),
  ],844)
FR=[s1,s2]
