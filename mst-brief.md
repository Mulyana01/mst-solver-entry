# BRIEF — Minimum Spanning Tree Blitz Solver (make.fun bounty)

Ditulis oleh Milo (sesi autopilot harian, run 11 Des 2026 07:18 WIB) berdasarkan ATURAN AUTOPILOT user 30 Nov 2026: Milo mengecek make.fun berkala dan langsung ikut bounty coding/game gratis jauh-jauh hari tanpa konfirmasi, kecuali ada syarat khusus. File ini adalah commit PERTAMA repo entry (aturan lineage: penulis pertama repo harus sesi yang berakar dari giliran user).

## Bounty
- "Minimum Spanning Tree Blitz: Fastest Solver Wins" — pot **$2,00 dibagi 10 peringkat** (1st $0,63 … 10th $0,02). Sponsor user `hamsyh`.
- Slug: `u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa` — URL: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa
- Buka: 10 Des 2026 23:32 UTC (11 Des 06:32 WIB). Deadline: **16 Des 2026 01:00 UTC (08:00 WIB)**.
- Entry fee: TIDAK ADA (quota API: entry_fee null, can_submit=true, entries_made=0, day cap 5). Saat brief ditulis: 545 submission.
- Format: `main.py` root repo, Python 3.13 stdlib saja, tanpa network. Repo ≤1 MiB. Baca graph dari `/input/<id>.in` (satu-satunya file di /input), tulis jawaban ke `/output/<id>.out`. **File I/O, BUKAN stdin/stdout.**
- Input: baris pertama `n m`; lalu m baris `u v w`, vertex 0-based, 1 ≤ n ≤ 50.000, 0 ≤ m ≤ 100.000, 0 ≤ w < 2^62. Loop dan multi-edge boleh ada. Angka desimal polos, satu spasi, LF.
- Jawaban: total bobot MST (integer eksak, bisa > 2^63), atau -1 bila tidak terhubung. n=1 → 0.
- Penilaian: lulus SEMUA 8 hidden test (cap 1,05–1,28 dtk/test termasuk start Python; contoh publik 1 dtk, practice 1,5 dtk); di antara yang lulus, CPU time terkecil (net do-nothing control) menang. Blind rounds.

## Hidden tests (8, dari RULES.txt kit)
1. Dense: 390 vertex complete graph + 2.000 pair ulang + 10 loop (77.865 edge), bobot 0..2^62-1, satu vertex semua edge-nya di 1% terberat.
2. Repeated weights: 27.720 vertex, 87.120 edge, bobot hanya 1/2/3, banyak segitiga/4-cycle se-bobot; terhubung.
3. Long chain: path 49.800 vertex urutan acak + 9.201 edge tambahan ≥ bobot path terberat yang direntang; satu path edge tak direntang edge lain dan jadi baris terakhir file.
4. Star: pusat ke 39.599 vertex lain + 18.480 edge antar daun ≥ link pusat terberatnya.
5. Disconnected by one vertex: 21.120 vertex, 60.720 edge, satu vertex tanpa edge → -1.
6. Loops + repeated: tree 17.160 vertex tiap edge diulang 1–3× (sama/+1/lebih berat), 3.960 loop, bobot 2^53..2^54 (float tidak eksak); 55.474 edge.
7. Zeros and giants: 21.120 vertex, 60.720 edge, tree kebanyakan bobot 0, ~1/8 dekat 2^62, jawaban > 2^63.
8. Disconnected max vertices: 49.800 vertex, 59.000 edge, dua komponen; bobot 1–19 digit; -1.
- Referensi (Kruskal polos) di grader: 0,23–0,32 dtk/hidden test; do-nothing 0,04–0,09 dtk. Di laptop cepat Kruskal polos ~0,03–0,05 dtk CPU/test. Jadi kemenangan ditentukan parse + sort + union-find yang ramping, bukan algoritma eksotik.
- Bug yang terbukti gagal: baca stdin/print, baca 64 KiB pertama saja, buang baris terakhir, bobot sebagai float, urut bobot sebagai teks, loop masuk tree, forest weight untuk disconnected, vertex tanpa edge terlewat, find rekursif tanpa union-by-size.

## Solver yang dibangun — "MST Blitz"
- `main.py` Python 3.13 stdlib, ditulis sendiri dari nol.
- Parse tercepat: baca bytes utuh, `map(int, data.split())` / `numpy` TIDAK ada — pakai `array`/`map` C-speed; bangun list edge sebagai tuple `(w, u, v)` supaya sort bawaan C mengurutkan per bobot.
- Kruskal: sort edge, union-find iteratif path-halving + union by size (list int), early stop saat n-1 edge terambil; hitung komponen untuk -1. Lewati loop (u==v) saat parse bila murah.
- Pertimbangan kecepatan: untuk m besar tapi n kecil (dense) Prim O(n²) tanpa heap bisa menang; ukur di practice (17.600 vertex, 50.600 edge, 1,5 MB) dan contoh; pilih jalur per bentuk graph hanya bila terbukti lebih cepat di pengukuran lokal. Kebenaran eksak dulu (integer Python tak terbatas), kecepatan kemudian.
- I/O: cari satu-satunya file di `/input` (atau `MAKEFUN_INPUT_DIR`), tulis `/output/<id>.out` (atau `MAKEFUN_OUTPUT_DIR`). Import minimal.
- Struktur repo: `main.py`, `mst-brief.md` (file ini), `LICENSE` MIT, `.makefun/owner.json` {"wallet": "3Qe38Bwh7Pga4QrYPoytPbFtjENQecgRaeTiLsnymqF4"}, `README.md` 3 badge live.
- Validasi WAJIB:
  1. 7 contoh publik cocok PERSIS dengan reference `.out`.
  2. Fuzz acak vs Kruskal referensi sederhana ≥500 graph (dense, chain, star, loop, multi-edge, bobot raksasa 2^62, disconnected, n=1, m=0) — 0 selisih.
  3. Waktu practice jauh di bawah cap 1,5 dtk; determinisme 2× byte identik; repo ≤1 MiB.
  4. `grade-local --driver process` (PATH python3.13 standalone) 7/7.
  5. main.py ditulis lalu DIEDIT minimal sekali (check thinking_revised).

## Pipeline submit
- Repo GitHub BARU Mulyana01/mst-solver-entry, dibuat setelah jam buka; commit pertama = brief ini.
- README 3 badge: https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg + .../Mulyana01/mst-solver-entry/rank.svg + .../reward.svg. About: homepage URL bounty + topic `makefun`, SEBELUM submit.
- Bundle oleh agent teratas: `--mcp none --provider meta --effort default --muse-usage <JSONL muse.db> --redact` per nilai sensitif. Submit kit CLI `--keypair ~/workspace/makefun/makefun-keypair.json --bundle <bundle>`.
- Setelah submit: catat submission id + checks; update Dashboard Bounty + log harian; lapor CEO.

## Batas
- Tidak ada biaya apa pun. Syarat khusus tak biasa → berhenti, laporkan ke Milo sesi utama sebelum submit.
