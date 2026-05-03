def compose(category, merchant, trigger, customer=None):
    name = merchant["identity"]["name"]
    trigger_type = trigger["kind"]
    suppression_key = trigger.get("suppression_key", "")

    performance = merchant.get("performance", {})
    ctr = performance.get("ctr", None)

    offers = merchant.get("offers", [])
    offer_text = offers[0]["title"] if offers else "a special offer"

    signals = merchant.get("signals", [])

    body = ""
    cta = "open_ended"
    send_as = "vera"

    # 1. Performance dip
    if trigger_type == "perf_dip":
        body = (
            f"{name}, aapka CTR abhi {ctr} hai - peers ~3% kar rahe hain.\n"
            f"Try promoting  {offer_text}\n"
            "Want me to create a better post for you?"
        )

    # 2. Research update
    elif trigger_type == "research_digest":
        digest = category.get("digest", [])
        if digest:
            item = digest[0]
            title = item.get("title", "")
            source = item.get("source", "")

            body = (
                f"{name}, new update \n"
                f"{title} ({source})\n"
                "Want a simple version you can share with customers?"
            )

    # 3. Customer recall
    elif trigger_type == "recall_due" and customer:
        cname = customer["identity"]["name"]

        body = (
            f"Hi {cname}, {name} clinic se \n"
            "Aapka checkup due hai.\n"
            "Reply YES to book."
        )

        return {
            "body": body,
            "cta": "reply_yes",
            "send_as": "merchant_on_behalf",
            "suppression_key": suppression_key,
            "rationale": "Customer recall reminder"
        }

    # 4. Default
    else:
        body = f"{name}, want help improving your business performance?"

    # Add extra suggestion if needed
    if "stale_posts" in str(signals):
        body += "\nAlso, aapne recent post nahi kiya - try posting to increase visibility."

    return {
        "body": body,
        "cta": cta,
        "send_as": send_as,
        "suppression_key": suppression_key,
        "rationale": f"Generated based on {trigger_type}"
    }