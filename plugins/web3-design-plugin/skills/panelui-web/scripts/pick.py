"""List matching PanelUI guides or resolve a local source and its registry dependencies. Read-only."""
from pathlib import Path
import argparse, hashlib, json, re
base = Path(__file__).resolve().parents[1]
refs = base / "references"
catalog = {row["name"]:row for row in json.loads((refs / "snapshot.json").read_text(encoding="utf8"))}
guides = {p.stem:p for p in (refs / "components").glob("*.md")}

def resolve(name, chain=()):
    if name not in catalog or name in chain:
        raise ValueError("Unavailable or recursive entry: " + name)
    row = catalog[name]
    parts = {}
    for dep in row["registry"]:
        parts.update(resolve(Path(dep).stem, (*chain, name)))
    for part in row["files"]:
        path = (base / "assets" / part).resolve()
        if not path.is_relative_to(base / "assets") or hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"][part]:
            raise ValueError("Snapshot mismatch: " + part)
    parts[name] = {"paths":["assets/" + part for part in row["files"]], "packages":row["dependencies"],"source":row["source"]}
    return parts

if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("query",nargs="?",default="")
    cli.add_argument("--source",action="store_true")
    cli.add_argument("--check",action="store_true")
    args=cli.parse_args()
    q=args.query.lower().strip().replace(" ","-")
    if args.check:
        index=(refs / "components.md").read_text(encoding="utf8")
        linked=set(re.findall(r"\(components/([^/()]+)\.md\)",index))
        if linked!=set(guides) or len(linked)!=93 or len(catalog)!=13 or not set(catalog)<=linked:
            cli.error("Index or source inventory mismatch")
        for key in catalog:
            resolve(key)
        print("OK: 93 guides and 13 source entries verified.")
    elif args.source:
        if q not in catalog:
            cli.error("Choose an exact snapshot name: "+", ".join(sorted(catalog)))
        print(json.dumps(resolve(q),indent=2))
    else:
        hits=[k for k in sorted(guides) if q in k]
        if not hits:
            cli.error("No matching guide")
        for k in hits:
            print(f"references/components/{k}.md" + ("  [source included]" if k in catalog else ""))
