import json, pathlib, re, hashlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
entries = json.loads((ROOT / "data/domains.json").read_text("utf-8"))["entries"]
policies = json.loads((ROOT / "data/policies.json").read_text("utf-8"))
seen = {}
for e in entries:
    assert e["type"] in ["DOMAIN", "DOMAIN-SUFFIX"]
    assert re.fullmatch(r"[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?", e["domain"]) and "." in e["domain"]
    assert not re.fullmatch(r"[0-9.]+", e["domain"])
    assert e["policy"] in policies and e["evidence"]
    key = (e["type"], e["domain"])
    assert key not in seen or seen[key] == e["policy"], (key, "conflicting policy")
    seen[key] = e["policy"]
    for url in e["evidence"]:
        assert url.startswith("https://") and "?" not in url and "@" not in url
# Detect overlapping suffix policies rather than silently relying on ordering.
for e in entries:
    for f in entries:
        if e is f or f["type"] != "DOMAIN-SUFFIX": continue
        if (e["domain"] == f["domain"] or e["domain"].endswith("." + f["domain"])):
            assert e["policy"] == f["policy"], (e["domain"], f["domain"], "overlap")
manifest = {}
for policy in sorted(policies):
    lines = sorted(set(e["type"] + "," + e["domain"] for e in entries if e["policy"] == policy))
    for client in ["shadowrocket", "clash"]:
        suffix = ".list" if client == "shadowrocket" else ".yaml"
        out = ROOT / "dist" / client / (policy.replace(" ", "-") + suffix)
        text = "# Generated: edit data/domains.json, then run scripts/build.py\n"
        text += "\n".join(lines) + "\n" if client == "shadowrocket" else "payload:\n" + "".join("  - '" + x + "'\n" for x in lines)
        out.write_text(text, encoding="utf-8", newline="\n")
        manifest[out.relative_to(ROOT).as_posix()] = {"rules": len(lines), "sha256": hashlib.sha256(text.encode()).hexdigest()}
(ROOT / "dist/manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"validated_domains": len(entries), "policies": len(policies), "artifacts": len(manifest), "phone_validated": False}))
