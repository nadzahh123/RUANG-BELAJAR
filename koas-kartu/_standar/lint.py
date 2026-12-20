import sys,re
T=["Definisi dan epidemiologi","Anatomi dan fisiologi normal","Etiologi dan faktor pencetus","Faktor risiko","Patofisiologi","Klasifikasi","Manifestasi klinis","Anamnesis","Pemeriksaan fisik","Pemeriksaan penunjang","Diagnosis dan diagnosis banding","Tatalaksana","Pencegahan dan tatalaksana jangka panjang","Farmakologi dan penulisan resep","Edukasi dan terapi non-farmakologis","Komplikasi","Prognosis","Kapan merujuk dan contoh SBAR","Kasus latihan","Rujukan gambar dan bacaan di buku"]
FIX={8:['Pertanyaan yang harus ditanyakan','Tanda bahaya'],11:['Kriteria diagnosis','Diagnosis banding'],14:['Obat dan cara kerjanya di tingkat molekul','Prinsip pemilihan obat','Singkatan resep dalam bahasa Latin','Contoh resep','Monografi obat gaya MIMS'],15:['Yang dikatakan kepada pasien','Terapi non-farmakologis'],18:['Kriteria rujukan','Contoh SBAR'],19:['Kasus 1','Kasus 2','Latihan roleplay dengan GPT']}
def secbody(t,n):
    m=re.search(r'(?ms)^## %d\. .*?(?=^## %d\. |\Z)'%(n,n+1),t); return m.group(0) if m else ''
bad=0
for f in sys.argv[1:]:
    t=open(f).read(); h=re.findall(r'^## (\d+)\. (.*)$',t,re.M); p=[]
    if [int(a) for a,_ in h]!=list(range(1,21)): p.append("urutan 1-20 salah")
    else:
        for (n,x),e in zip(h,T):
            if not x.startswith(e): p.append(f"{n}: {x} != {e}")
    for n,names in FIX.items():
        h=re.findall(r'^### (\d+)\.(\d+) (.*)$',secbody(t,n),re.M)
        got=[(a,b,x) for a,b,x in h if int(a)==n]
        if len(got)!=len(names) or any(x[2].startswith(e)==False or int(x[1])!=i+1 for i,(x,e) in enumerate(zip(got,names))): p.append(f"sub-bagian {n} tidak baku: {[g[2][:25] for g in got]}")
    w=len(t.split()); im=len(re.findall(r'^!\[',t,re.M))
    if w<8000: p.append(f"kata {w}<8000")
    if im<8: p.append(f"gambar {im}<8")
    if 'Monografi obat gaya MIMS' not in t: p.append("MIMS tidak ada")
    print(f, "OK" if not p else p); bad+=bool(p)
sys.exit(bad)
