# password-strength-checker

Estimate password strength locally: entropy, character classes, and concrete feedback. Nothing is stored or sent.

## Features
- Entropy estimate from character pool size
- Checks length, classes, repeats and common patterns
- Never prints or stores the password
- No external dependencies

## Usage

```bash
python3 password_strength_checker.py
python3 password_strength_checker.py --help
```

## Tests

```bash
python3 -m unittest test_password_strength_checker -v
```

## License

MIT
