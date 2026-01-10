# Password Strength Checker (CLI)

A simple and ethical password strength checker.

---

## Features
- Strength detection (WEAK / MEDIUM / STRONG)
- Rule breakdown (--show)
- Strong password suggestion (--suggest)
- JSON output (--json)

---

## Usage
```bash
python password_strength_checker.py <password> [--show] [--suggest] [--json]
```

---

## Security Note
- No password is stored
- No network access
- Fully offline & safe

---

## ▶️ Usage Examples

- Basic check
```bash
python password_strength_checker.py hello123
```

- Rule breakdown
```bash
python password_strength_checker.py hello123 --show
```

- Suggest strong password
```bash
python password_strength_checker.py hello123 --suggest
```

- JSON output
```bash
python password_strength_checker.py hello123 --json
```

---
