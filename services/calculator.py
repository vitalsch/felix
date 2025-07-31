
def calc_summary(data: list) -> str:
    betraege = [entry["betrag"] for entry in data if "betrag" in entry]
    total = sum(betraege)
    return f"Gesamtsumme: CHF {total:.2f}"
