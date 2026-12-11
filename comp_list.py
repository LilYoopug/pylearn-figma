import json,re,collections
S=json.load(open('v2/applied.json'))
CAT={
'BUTTON':['btn *','wide go','wide out','settings-save-btn','mat-foot-btn *','chip run','chip reset','chip','lab-study-run','back','.x','.snd','navbtn*','mat-topic-btn','settings-swatch-btn*','settings-choice*','lab-mk-tab*'],
'INPUT':['ob-input','lab-editor','settings-name-row','slot','arrange','.line'],
'CHOICE':['ob-tier-card','opt *','chip default'],
'BAR':['lhead','bar','footnav','learn-sticky','pagehead','mat-reader-head','mat-reader-foot','foot *','rev-foot','lab-filebar','lab-toolbar','lab-mk-actions','lab-mk-switch','lab-snippet-bar','lab-term-head'],
'BADGE':['lab-slide-badge*','ob-timer','.hearts','mat-tag-pill','mat-hero-badge','rev-pill*','lab-filetab','tile-tip','lab-pips'],
'CARD':['widget *','mat-unit-head','mat-topic *','mat-hero','mat-locked-hero','mat-pitfall','ob-obj-card','ob-obj-row*','statbox','res','rev-card','rev-row','rev-empty-ok','lab-mission','lab-help-card*','lab-explain','lab-verdict*','popover*','settings-card'],
'CODE/TERMINAL':['code','lab-snippet-box','lab-term','lab-term-card*','lab-sol-pre'],
'OVERLAY':['scrim','.sheet'],
'PATH NODE':['tile cur','tile locked*','tile jump','sbreak'],
'ICON':['arrow icon','Star','Lock','FastForward','ModuleIcon','NavHome','Book','NavSettings','Arrow','Check','Play','Close','Trophy','Speaker','Heart*','Target','Alert','ring'],
}
def cat(n):
    for c,l in CAT.items():
        for p in l:
            if n==p or (p.endswith('*') and n.startswith(p[:-1])): return c
def texts(n):
    if n.get("type")=="text": return [n.get("text","")]
    return [t for k in n.get("children",[]) for t in texts(k)]
out=["# PyLearn — Daftar komponen per layar","","Format: `[KATEGORI] nama-komponen` — label (×jumlah). Nama = nama layer di file FigCraft (state ada di nama: disabled, on, open, right, wrong, locked).",""]
total=collections.defaultdict(collections.Counter)
for s in S:
    f=s["params"];found=collections.OrderedDict()
    def w(n,root=False,par=None):
        nm=n.get("name","");c=None if root or n.get("type")=="text" and nm!='ob-input' else cat(nm)
        if c and not (c=="ICON" and nm==par):
            t=[x.replace('\xa0',' ').replace('\n',' ').strip() for x in texts(n)]
            lab=' / '.join([x for x in t if x][:2])
            if c in('BAR','CODE/TERMINAL','OVERLAY') or nm=='lab-editor': lab=lab[:30] if c=='BAR' else ''
            e=found.setdefault((c,nm),[0,[]]);e[0]+=1
            if lab and lab[:50] not in e[1]: e[1].append(lab[:50])
            total[c][nm]+=1
        for k in n.get("children",[]): w(k,False,nm)
    w(f,True)
    out.append(f"## {f['name']}")
    for c in CAT:
        for (cc,nm),(k,l) in found.items():
            if cc!=c: continue
            lab='; '.join(f'“{x}”' for x in l[:4])+(f' (+{len(l)-4} lain)' if len(l)>4 else '')
            out.append(f"- [{c}] `{nm}`"+(f" — {lab}" if lab else "")+(f" (×{k})" if k>1 else ""))
    out.append("")
out+=["## Indeks komponen unik"]+[f"- **{c}**: "+', '.join(f'`{n}`' for n in sorted(total[c])) for c in CAT]
open('figcraft_screens/COMPONENTS.md','w').write('\n'.join(out)+'\n')
