import argparse
import re
import json
import random
import string

def check_password(password):
    rules = {
        "length": len(password) >= 8,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "number": bool(re.search(r"[0-9]", password)),
        "special": bool(re.search(r"[!@#$%^&*()_+=\-{}[\]:;\"'<>,.?/]", password)),
    }

    score = sum(rules.values())

    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    return rules, strength


def generate_strong_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(random.choice(chars) for _ in range(length))


def main():
    parser = argparse.ArgumentParser(
        description="Password Strength Checker (CLI)"
    )
    parser.add_argument("password", help="Password to check")
    parser.add_argument("--show", action="store_true", help="Show rule results")
    parser.add_argument("--suggest", action="store_true", help="Suggest strong password")
    parser.add_argument("--json", action="store_true", help="Output in JSON format")

    args = parser.parse_args()

    rules, strength = check_password(args.password)

    if args.json:
        output = rules.copy()
        output["strength"] = strength
        print(json.dumps(output, indent=2))
        return

    if args.show:
        print("\nRule Check:")
        print("-" * 30)
        print(f"Length >= 8        : {'✅' if rules['length'] else '❌'}")
        print(f"Uppercase letter  : {'✅' if rules['uppercase'] else '❌'}")
        print(f"Lowercase letter  : {'✅' if rules['lowercase'] else '❌'}")
        print(f"Number            : {'✅' if rules['number'] else '❌'}")
        print(f"Special character : {'✅' if rules['special'] else '❌'}")
        print("-" * 30)

    print(f"Password Strength : {strength}")

    if args.suggest and strength != "STRONG":
        print("\nSuggestions:")
        for key, value in rules.items():
            if not value:
                print(f"- Add {key}")
        print(f"Example strong password: {generate_strong_password()}")


if __name__ == "__main__":
    main()
