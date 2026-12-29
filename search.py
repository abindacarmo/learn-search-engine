from rank_bm25 import BM25Okapi

# 1. Koleksi "buku": tiap teks adalah satu dokumen
dokumen = [
    "Estudante sira aprende iha eskola",
    "Governu harii estrada foun iha Baucau",
    "Agrikultor sira kuda batar iha foho",
]

# 2. Pecah tiap dokumen jadi daftar kata (tokenization)
korpus = [d.lower().split() for d in dokumen]

# 3. Buat "katalog" BM25 dari semua dokumen
bm25 = BM25Okapi(korpus)

# 4. Terima kata pencarian, perlakukan sama seperti dokumen
query = input("Buka: ").lower().split()

# 5. Beri nilai tiap dokumen
skor = bm25.get_scores(query)

# 6. Tampilkan dari nilai tertinggi, hanya yang cocok
hasil = sorted(zip(skor, dokumen), reverse=True)
ditemukan = False
for nilai, teks in hasil:
    if nilai > 0:
        print(f"{nilai:.2f}  {teks}")
        ditemukan = True

if not ditemukan:
    print("La hetan rezultadu.")