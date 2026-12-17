"""Core of ARA 1370: curation of collection METADATA only.

This tool never invents, stores or displays vocabulary or facts about any
Indigenous language or people. It only applies a conservative readiness rule
to metadata the user supplies (authorization, access, community review and
metadata completeness as declared by the user — never verified here).
"""
from collections import Counter
from xml.sax.saxutils import escape

AUTHORIZATIONS = {"documented", "pending", "unknown"}
ACCESSES = {"public", "restricted", "community-only"}
READY_MIN_COMPLETENESS = 70.0


def completeness(item):
    done = float(item.get("metadata_fields_done", 0))
    total = float(item.get("metadata_fields_total", 0))
    if total <= 0:
        return 0.0
    return round(min(done, total) / total * 100, 1)


def validate(items):
    if not isinstance(items, list) or not items:
        raise ValueError("no items")
    seen = set()
    for it in items:
        if not isinstance(it, dict):
            raise ValueError("item must be an object")
        for field in ("id", "title", "language_label"):
            if not str(it.get(field, "")).strip():
                raise ValueError(f"item without {field}")
        if it["id"] in seen:
            raise ValueError(f"duplicate id: {it['id']}")
        seen.add(it["id"])
        if it.get("authorization") not in AUTHORIZATIONS:
            raise ValueError(f"unknown authorization: {it.get('authorization')}")
        if it.get("access") not in ACCESSES:
            raise ValueError(f"unknown access: {it.get('access')}")
        done, total = it.get("metadata_fields_done"), it.get("metadata_fields_total")
        if not isinstance(done, (int, float)) or not isinstance(total, (int, float)):
            raise ValueError(f"metadata counts must be numbers: {it['id']}")
        if total <= 0 or done < 0 or done > total:
            raise ValueError(f"bad metadata counts: {it['id']}")
        if not isinstance(it.get("community_review"), bool):
            raise ValueError(f"community_review must be true/false: {it['id']}")


def curate_item(item):
    """Conservative rule. Restricted/community-only is NEVER public-ready."""
    pct = completeness(item)
    reasons = []
    if item["access"] != "public":
        reasons.append("access_not_public")
        state = "restricted"
    else:
        if item["authorization"] != "documented":
            reasons.append("authorization_not_documented")
        if not item["community_review"]:
            reasons.append("community_review_missing")
        if pct < READY_MIN_COMPLETENESS:
            reasons.append("metadata_below_70")
        state = "ready" if not reasons else "on_hold"
    return {**item, "completeness_pct": pct, "state": state, "reasons": reasons}


def curate(items):
    validate(items)
    enriched = [curate_item(it) for it in items]
    by_state = {"ready": 0, "on_hold": 0, "restricted": 0}
    by_state.update(Counter(it["state"] for it in enriched))
    avg = round(sum(it["completeness_pct"] for it in enriched) / len(enriched), 1)
    return {
        "agent": "ara1370", "date": "2026-12-17", "count": len(enriched),
        "by_state": by_state, "average_completeness_pct": avg,
        "ready_min_completeness_pct": READY_MIN_COMPLETENESS,
        # Only ready items may appear in a public showcase. Restricted and
        # community-only items are excluded here with no exception.
        "public_showcase": [
            {"id": it["id"], "title": it["title"], "language_label": it["language_label"]}
            for it in enriched if it["state"] == "ready"
        ],
        "items": enriched,
    }


def demo_items():
    """Deterministic, explicitly FICTIONAL collections. No real language,
    people, vocabulary or facts are represented."""
    label = "language name as provided by the community (placeholder)"
    return [
        {"id": "fic-a", "title": "Fictional collection A", "language_label": label,
         "authorization": "documented", "provenance": "Fictional provenance note A",
         "access": "public", "format": "audio (fictional)", "metadata_fields_done": 9,
         "metadata_fields_total": 10, "community_review": True},
        {"id": "fic-b", "title": "Fictional collection B", "language_label": label,
         "authorization": "documented", "provenance": "Fictional provenance note B",
         "access": "public", "format": "text (fictional)", "metadata_fields_done": 7,
         "metadata_fields_total": 10, "community_review": True},
        {"id": "fic-c", "title": "Fictional collection C", "language_label": label,
         "authorization": "pending", "provenance": "Fictional provenance note C",
         "access": "public", "format": "audio (fictional)", "metadata_fields_done": 10,
         "metadata_fields_total": 10, "community_review": True},
        {"id": "fic-d", "title": "Fictional collection D", "language_label": label,
         "authorization": "documented", "provenance": "Fictional provenance note D",
         "access": "public", "format": "video (fictional)", "metadata_fields_done": 4,
         "metadata_fields_total": 10, "community_review": False},
        {"id": "fic-e", "title": "Fictional collection E", "language_label": label,
         "authorization": "documented", "provenance": "Fictional provenance note E",
         "access": "community-only", "format": "audio (fictional)", "metadata_fields_done": 10,
         "metadata_fields_total": 10, "community_review": True},
        {"id": "fic-f", "title": "Fictional collection F", "language_label": label,
         "authorization": "unknown", "provenance": "Fictional provenance note F",
         "access": "restricted", "format": "text (fictional)", "metadata_fields_done": 5,
         "metadata_fields_total": 10, "community_review": False},
    ]


def chart_svg(items):
    s = curate(items)
    rows = [("Ready for public showcase", s["by_state"]["ready"], "#a3e635"),
            ("On hold", s["by_state"]["on_hold"], "#fbbf24"),
            ("Restricted / community-only", s["by_state"]["restricted"], "#f87171")]
    mx = max(v for _, v, _ in rows) or 1
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Curation shelves by state">',
           '<rect width="880" height="460" fill="#04150c"/>',
           '<text x="48" y="58" fill="#ecfdf5" font-family="system-ui" font-size="28" font-weight="700">ARA 1370 — Curation shelves (fictional demo)</text>',
           f'<text x="48" y="90" fill="#a7d7c0" font-family="system-ui" font-size="16">{s["count"]} fictional items · average metadata completeness {s["average_completeness_pct"]}% · 2026-12-17</text>']
    for i, (label, value, color) in enumerate(rows):
        y = 140 + i * 96
        w = value / mx * 560
        out.append(f'<rect x="48" y="{y}" width="784" height="64" rx="16" fill="#0a2e1a" stroke="#1d5c3a"/>')
        out.append(f'<rect x="48" y="{y}" width="{max(w, 8):.1f}" height="64" rx="16" fill="{color}" opacity="0.85"/>')
        out.append(f'<text x="72" y="{y + 40}" fill="#ecfdf5" font-family="system-ui" font-size="18" font-weight="600">{escape(label)}</text>')
        out.append(f'<text x="800" y="{y + 42}" fill="#ecfdf5" font-family="system-ui" font-size="26" font-weight="800" text-anchor="end">{value}</text>')
    out.append('<text x="48" y="440" fill="#93c5ab" font-family="system-ui" font-size="14">Restricted / community-only material is never shown in a public showcase.</text>')
    out.append('</svg>')
    return "\n".join(out) + "\n"
