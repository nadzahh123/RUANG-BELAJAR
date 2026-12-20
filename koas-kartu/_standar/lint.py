import sys,re
T=["Definisi dan epidemiologi","Anatomi dan fisiologi normal","Etiologi dan faktor pencetus","Faktor risiko","Patofisiologi","Klasifikasi","Manifestasi klinis","Anamnesis","Pemeriksaan fisik","Pemeriksaan penunjang","Diagnosis dan diagnosis banding","Tatalaksana","Pencegahan dan tatalaksana jangka panjang","Farmakologi dan penulisan resep","Edukasi dan terapi non-farmakologis","Komplikasi","Prognosis","Kapan merujuk dan contoh SBAR","Kasus latihan","Rujukan gambar dan bacaan di buku"]
bad=0
for f in sys.argv[1:]:
    t=open(f).read(); h=re.findall(r'^## (\d+)\. (.*)$',t,re.M); p=[]
    if [int(a) for a,_ in h]!=list(range(1,21)): p.append("urutan 1-20 salah")
    else:
        for (n,x),e in zip(h,T):
            if not x.startswith(e): p.append(f"{n}: {x} != {e}")
    w=len(t.split()); im=len(re.findall(r'^!\[',t,re.M))
    if w<8000: p.append(f"kata {w}<8000")
    if im<8: p.append(f"gambar {im}<8")
    if 'Monografi obat gaya MIMS' not in t: p.append("MIMS tidak ada")
    print(f, "OK" if not p else p); bad+=bool(p)
sys.exit(bad)
