def validate_claim_ids(data):
    valid = []
    for item in data:
        if len(item["value"]) >= 8:
            valid.append(item)
    return valid


def validate_phones(data):
    valid = []
    for item in data:
        if "-" in item["value"]:
            valid.append(item)
    return valid


def validate_addresses(data):
    valid = []
    for item in data:
        if len(item["value"]) > 15:
            valid.append(item)
    return valid


def apply_validation(extracted):
    return {
        "claim_ids": validate_claim_ids(extracted["claim_ids"]),
        "names": extracted["names"],
        "phones": validate_phones(extracted["phones"]),
        "addresses": validate_addresses(extracted["addresses"])
    }