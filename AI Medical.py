import re

# Sample safe medicine list with max dosages (for demo)
safe_medicines = {
    "paracetamol": 4000,   # max daily mg
    "ibuprofen": 1200,
    "amoxicillin": 1500,
    "atorvastatin": 80,
}

def extract_medicines(prescription_text):
    """
    Extract medicine names and dosages from the text.
    Assumes format like: 'Paracetamol 500mg twice a day'
    """
    # Regex to match medicine name and dosage (simple)
    pattern = r'(\b[a-zA-Z]+\b)\s+(\d+)\s*mg'
    matches = re.findall(pattern, prescription_text.lower())
    return matches

def verify_prescription(prescription_text):
    errors = []
    meds = extract_medicines(prescription_text)
    if not meds:
        return "No medicines found in the prescription."

    for med, dose_str in meds:
        dose = int(dose_str)
        if med not in safe_medicines:
            errors.append(f"Medicine '{med}' is not recognized or safe.")
        else:
            max_dose = safe_medicines[med]
            if dose > max_dose:
                errors.append(f"Dose for '{med}' ({dose}mg) exceeds max allowed ({max_dose}mg).")

    if errors:
        return "Verification Errors:\n" + "\n".join(errors)
    else:
        return "Prescription verified: all medicines and dosages are safe."

# Example usage:
prescription = """
Paracetamol 500mg twice a day,
Ibuprofen 800mg three times daily,
Amoxicillin 1600mg once a day
"""

result = verify_prescription(prescription)
print(result)
