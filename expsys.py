diseases = {
    "Cold": ["cough", "sneezing", "runny nose"],
    "Flu": ["fever", "cough", "body ache"],
    "Allergy": ["sneezing", "itchy eyes", "runny nose"],
    "Bronchitis": ["cough", "chest pain", "fever"]
}

def getsymptom(candidates, diseases):
    if not candidates:
        return []

    # 1. Collect unique symptoms from remaining candidates
    unique_symptoms = set()
    for c in candidates:
        for symptom in diseases[c]:
            unique_symptoms.add(symptom)

    # 2. Score each symptom based on how well it splits remaining candidates
    symptom_score = {}
    for symptom in unique_symptoms:
        have = 0
        for c in candidates:
            if symptom in diseases[c]:
                have += 1

        nohave = len(candidates) - have
        if have > 0 and nohave > 0:
            score = min(have, nohave) / len(candidates)
            symptom_score[symptom] = score

    # 3. Sort symptoms by score (descending)
    item_tosort = []
    for item_name, item_score in symptom_score.items():
        item_tosort.append((item_name, item_score))

    def get_score(item):
        return item[1]

    sorted_symptoms = sorted(item_tosort, key=get_score, reverse=True)

    # 4. Extract symptom names only
    sorted_symptoms_only = []
    for item in sorted_symptoms:
        sorted_symptoms_only.append(item[0])

    return sorted_symptoms_only


def diagnose():
    asked = set()
    candidates = set(diseases.keys())

    print("--- DISEASE DIAGNOSIS EXPERT SYSTEM ---")

    while len(candidates) > 1:
        print(f"\nPossible diseases remaining: {candidates}")

        discriminating = getsymptom(candidates, diseases)
        if not discriminating:
            break

        # Filter out symptoms already asked
        unanswered = []
        for s in discriminating:
            if s not in asked:
                unanswered.append(s)

        if not unanswered:
            break

        symptom = unanswered[0]
        asked.add(symptom)

        response = input(f"Do you have symptom '{symptom}'? (y/n): ").strip().lower()

        # Update candidate set based on user answer
        if response == 'y':
            candidates = {d for d in candidates if symptom in diseases[d]}
        else:
            candidates = {d for d in candidates if symptom not in diseases[d]}

    print("\n--- FINAL DIAGNOSIS ---")
    if candidates:
        print(f"Likely diagnosis: {list(candidates)[0]}")
    else:
        print("No matching disease found based on your symptoms.")


diagnose()