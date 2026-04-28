# src/extractor.py

import re


# ---------- CLAIM IDs ----------
def extract_claim_ids(lines):
    results = []

    for idx, line in enumerate(lines):
        matches = re.findall(r'\b\d{8,}\b', line)

        for match in matches:
            if "claim" in line.lower():
                confidence = 0.95 if "claim number" in line.lower() else 0.8

                results.append({
                    "value": match,
                    "type": "primary" if "claim number" in line.lower() else "secondary",
                    "line": line,
                    "line_index": idx,
                    "confidence": confidence
                })

    return results


# ---------- NAME ----------
def extract_names(lines):
    results = []

    for idx, line in enumerate(lines):
        if "insured" in line.lower():
            parts = line.split(":")
            if len(parts) > 1:
                name = parts[1].strip()
                if name:
                    confidence = 0.95 if "insured" in line.lower() else 0.7

                    results.append({
                        "value": name,
                        "line": line,
                        "line_index": idx,
                        "confidence": confidence
    })

    return results


# ---------- PHONE (FIXED) ----------
def extract_phones(lines):
    results = []

    for idx, line in enumerate(lines):
        # Only match proper phone format
        matches = re.findall(r'\b\d{3}[- ]\d{3}[- ]\d{4}\b', line)

        for match in matches:
            confidence = 0.9 if "-" in match else 0.7
            results.append({
                "value": match,
                "line": line,
                "line_index": idx,
                "confidence": confidence
            })

    return results


# ---------- ADDRESS ----------
def extract_addresses(lines):
    results = []

    for idx, line in enumerate(lines):
        line_clean = line.strip()

        # Must contain number + common address keywords
        if any(char.isdigit() for char in line_clean):
            if any(word in line_clean.upper() for word in [
                "DRIVE", "STREET", "ROAD", "AVE", "LANE", "BLVD", "COURT"
            ]):
                # Must not contain unwanted patterns
                if "CLAIM" not in line_clean and "POBOX" not in line_clean:
                    results.append({
                        "value": line_clean,
                        "line": line,
                        "line_index": idx,
                        "confidence": 0.9
                    })

    return results


# ---------- MAIN ----------
def extract_all(lines):
    return {
        "claim_ids": extract_claim_ids(lines),
        "names": extract_names(lines),
        "phones": extract_phones(lines),
        "addresses": extract_addresses(lines)
    }