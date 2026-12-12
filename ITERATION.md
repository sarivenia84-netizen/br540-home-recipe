# ITERATION — BR540 home recipe (u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

## Kandidat (10 via LLM nemotron-3.5-lightning, NIM, temp 0.7-1.1)
Dibangkitkan 10 resep lengkap (cands.json), dikompresi ke <=1000 char masing-masing (compressed.json, 763-989 char).

## Skoring rubrik proxy judge (judge1.py, brief rumah verbatim, 0-10)
- i8: 4.0 (proporsi samar) - disingkirkan
- sembilan lainnya: 7.0-6.0 (seri) -> RR pairwise untuk bedakan

## Round-robin pairwise dua arah (judge2.py, top 5: i0,i2,i3,i5,i7)
Skor game (0.5+0.1*margin per call, 2 arah):
- i2: 4.8 (JUARA) - 763 char (tie-break bytes paling kecil)
- i0: 4.3, i5: 4.0, i7: 3.6, i3: 3.3
(i1,i4,i6,i9 kalah di rubrik; i8 kalah jelas)

## Polish + versi final
Kritik judge: oakmoss overpowering; "200% alcohol"/"EDI" typo; sumber samar; asumsi drops/ml tidak jelas.
Diperbaiki dalam versi final: oakmoss 8->6 drops, "96% perfumer's alcohol", "EDP", sumber spesifik (Eden Botanicals / Perfumer's Apprentice / Amazon), asumsi ~20 drops/ml dinyatakan, catatan settling konkret.
Final: 984 char (di bawah cap 1000, tie-break bytes baik).
