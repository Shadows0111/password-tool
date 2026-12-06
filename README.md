# Password Toolkit

A small Python tool that **analyzes password strength** and **generates secure random passwords**. It comes with a command-line interface (CLI) and a windowed interface (GUI). No external dependencies, only the Python standard library.

## Features

- Strength score (0-100) and level (Very weak, Weak, Medium, Strong, Very strong)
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
python parola_araci.py check

# Generate one 16-character password
python parola_araci.py generate

# Generate 5 passwords, 24 characters long, without symbols
python parola_araci.py generate --length 24 --count 5 --no-symbols
```

Options for `generate`:

| Option | Meaning |
| --- | --- |
| `--length N` | Password length (default 16) |
| `--count N` | How many passwords to generate |
| `--no-upper` | No uppercase letters |
| `--no-digits` | No digits |
| `--no-symbols` | No symbols |

Example output of `check`:

```
Score   : 74/100
Level   : Strong
Entropy : 59.5 bits

Suggestions:
  - A password of 12 characters or more is much safer.
  - Add special characters (like !, @, #).
```

### Windowed version (GUI)

```bash
python parola_araci_gui.py
```

- **Check Password** tab: type a password and watch the strength meter update live.
- **Generate Password** tab: choose a length and options, generate a password and copy it to the clipboard.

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
