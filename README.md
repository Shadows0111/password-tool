# Parola Aracı (Password Toolkit)

A small command-line tool written in Python that **analyzes password strength** and **generates secure random passwords**. No external dependencies, only the standard library.

Parola gücünü analiz eden ve güvenli rastgele parola üreten, bağımlılığı olmayan küçük bir komut satırı aracı.

## Features / Özellikler

- Strength score (0-100) and level (Çok zayıf → Çok güçlü)
- Entropy estimate in bits (`length * log2(character pool)`)
- Detects common passwords, sequences (`abc`, `123`) and repeats (`aaa`)
- Gives concrete suggestions to improve the password
- Cryptographically secure generation with `random.SystemRandom` (OS entropy source)
- Hidden input with `getpass`, so the password is not echoed or saved in shell history

## Usage / Kullanım

Requires Python 3.8+.

```bash
# Analyze a password (input is hidden)
python parola_araci.py kontrol

# Generate one 16-character password
python parola_araci.py uret

# Generate 5 passwords, 24 characters, no symbols
python parola_araci.py uret --uzunluk 24 --adet 5 --sembol-yok
```

Example output:

```
Puan    : 62/100
Seviye  : Orta
Entropi : 52.4 bit

Öneriler:
  - 12 karakter veya daha uzun bir parola çok daha güvenlidir.
  - Özel karakter ekle (!, @, # gibi).
```

## GUI / Pencereli sürüm

A windowed version built with `tkinter` (ships with Python). Keep it in the same folder as `parola_araci.py`.

```bash
python parola_araci_gui.py
```

- Live strength meter while you type, with show/hide toggle
- Password generator with length slider, options and a copy button

## Tests / Testler

```bash
python -m unittest -v
```

## What I learned / Neler öğrendim

- Password entropy and why length matters
- Difference between `random` and secure randomness (`random.SystemRandom`)
- Building a CLI with `argparse`, a window UI with `tkinter`, and unit tests with `unittest`

## Ideas for the future / Gelecek fikirler

- Check against a large leaked-password list (e.g. offline wordlist)
- Passphrase generator (random words)

## License

MIT
