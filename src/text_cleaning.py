def clean_lines(lines):
    cleaned = []

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        # Skip empty lines
        if not line:
            i += 1
            continue

        # Merge "Insured:" + next line
        if line.lower().startswith("insured") and i + 1 < len(lines):
            next_line = lines[i + 1].strip()
            merged = f"{line} {next_line}"
            cleaned.append(merged)
            i += 2
            continue

        # Merge address lines (simple heuristic)
        if line.isupper() and any(char.isdigit() for char in line):
            cleaned.append(line)
            i += 1
            continue

        # Normal line
        cleaned.append(line)
        i += 1

    return cleaned


def join_text(lines):
    return "\n".join(lines)


if __name__ == "__main__":
    sample_lines = [
        "Insured:",
        "Myrtle Burk",
        "Claim number: 0823814694"
    ]

    cleaned = clean_lines(sample_lines)

    print("\nCleaned Lines:\n")
    for l in cleaned:
        print(l)