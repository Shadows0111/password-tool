# Password Toolkit (Parola Aracı)

A small Python tool that **analyzes password strength** and **generates secure random passwords**. It comes with a command-line interface (CLI) and a windowed interface (GUI). No external dependencies, only the Python standard library.

> The program's on-screen messages are in Turkish.

## Features

- Strength score (0-100) and level (from "Çok zayıf" / very weak to "Çok güçlü" / very strong)
- Entropy estimate in bits (`length * log2(character pool size)`)
- Detects common passwords, sequences (`abc`, `123`) and repeated characters (`aaa`)
- Gives concrete suggestions to improve a password
- Cryptographically secure generation with `random.SystemRandom` (uses the operating system's entropy source)
- Hidden input with `getpass`, so the password is not echoed or saved in shell history
- GUI with a live strength meter, a show/hide toggle, a length slider and a copy button

## Files

| File | Purpose |
| --- | --- |
| `parola_araci.py` | Core logic and command-line interface |
| `parola_araci_gui.py` | Windowed version built with `tkinter` |
| `test_parola_araci.py` | Unit tests |

Keep `parola_araci.py` and `parola_araci_gui.py` in the same folder, because the GUI imports its functions from the core file.

## Usage

Requires Python 3.8+.

### Command line

```bash
# Analyze a password (input is hidden)
python parola_araci.py kontrol

# Generate one 16-character password
python parola_araci.py uret

# Generate 5 passwords, 24 characters long, without symbols
python parola_araci.py uret --uzunluk 24 --adet 5 --sembol-yok
```

Command names: `kontrol` = check, `uret` = generate.

Options for `uret`:

| Option | Meaning |
| --- | --- |
| `--uzunluk N` | Password length (default 16) |
| `--adet N` | How many passwords to generate |
| `--buyuk-yok` | No uppercase letters |
| `--rakam-yok` | No digits |
| `--sembol-yok` | No symbols |

Example output of `kontrol`:

```
Puan    : 62/100
Seviye  : Orta
Entropi : 52.4 bit

Öneriler:
  - 12 karakter veya daha uzun bir parola çok daha güvenlidir.
  - Özel karakter ekle (!, @, # gibi).
```

(Score 62/100, level "medium", entropy 52.4 bits, with suggestions to use 12 or more characters and add a special character.)

### Windowed version (GUI)

```bash
python parola_araci_gui.py
```

- **Parola Kontrol** tab: type a password and watch the strength meter update live.
- **Parola Üret** tab: choose a length and options, generate a password and copy it to the clipboard.

## Tests

```bash
python -m unittest -v
```

## What I learned

- Password entropy and why length matters more than clever substitutions
- Why security-sensitive code uses secure randomness (`random.SystemRandom`) instead of the regular `random` functions
- Building a CLI with `argparse`, a window UI with `tkinter`, and unit tests with `unittest`
- Splitting a program into reusable functions so the CLI and the GUI share the same logic

## Ideas for the future

- Check passwords against a large leaked-password wordlist (offline)
- Passphrase generator (random words)
- Add a screenshot of the GUI to this README

## License

MIT
