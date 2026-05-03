from bot import compose

category = {
    "digest": [{"title": "Fluoride reduces cavities 38%", "source": "JIDA Oct"}]
}

merchant = {
    "identity": {"name": "Dr. Meera"},
    "performance": {"ctr": 0.021},
    "offers": [{"title": "Dental Cleaning @ ₹299"}],
    "signals": ["stale_posts"]
}

trigger = {
    "kind": "perf_dip",
    "suppression_key": "test123"
}

result = compose(category, merchant, trigger)

print("\nOUTPUT:\n")
print(result)