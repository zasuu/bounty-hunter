# BH-05 — One Sentence That Fixes Coding Agents

Micro bounty make.fun (program/v1, free entry, total hadiah $2).

- Bounty: One Sentence That Fixes Coding Agents
  (`u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b`)
- Deadline: 9 Desember 2026, 05:15 WIB (submit awal)
- Entry: satu kalimat, 132 karakter — lihat `main.py` (`ENTRY`)

## Cara jalan

```sh
python3 main.py
```

Program membuat `/output` bila belum ada, lalu menulis kalimat entry
(satu baris + satu newline penutup) ke `/output/entry.txt` (overwrite,
UTF-8) dan keluar dengan kode 0.

## Batasan

Python 3 standard library saja (`pathlib`). Tanpa dependensi, tanpa
network, tanpa argumen CLI, tanpa baca input eksternal, dan tanpa file
lain selain `/output/entry.txt`. Kalimat entry tidak diubah.

## Lisensi

MIT (OSI-approved) — lihat `LICENSE`.
