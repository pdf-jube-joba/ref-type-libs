import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
STD = set("""
root Program Logic Logic/Proposition Logic/Equality Logic/Equality/Prop Logic/Equality/Transport
Logic/Relation Logic/Algebra Logic/Algebra/Def
Data Data/Bool Data/Bool/Prop Data/Bool/ConditionalLaws Data/Bool/Choose
Data/Bool/Classical Data/Bool/Classical/Cases Data/Pair Data/Pair/Prop
Data/Nat Data/Nat/Iteration Data/Nat/Iteration/Def Data/Nat/Iteration/Prop Data/Nat/Basic
Data/Nat/Basic/Def Data/Nat/Basic/Prop Data/List Data/List/Mapping Data/List/Mapping/Prop
Data/List/Mapping/Composition Data/List/Mapping/Composition/Prop Data/List/Folding Data/List/Folding/Prop
Data/List/AllPredicates Data/List/All Data/List/Splits Data/List/Prop Data/List/Last Data/List/Replace
Data/List/Membership Data/List/Membership/Append Data/List/DistinctPredicates Data/List/Distinct
Data/List/Distinct/Cover Data/List/Distinct/Mapping
Alg Alg/Monoid Alg/Alg Alg/Ring Alg/Field
""".split())
CATEGORY = set("""
root Category Category/Prop Category/Isomorphism Functor Natural Natural/Operations Natural/Operations/Laws
Natural/Whiskering Natural/Whiskering/Context/Laws Natural/Isomorphism
FunctorCategory Kan Kan/Along/Prop
""".split())
TARGETS = {
    "std.Data.List.Mapping.Composition.Prop": "mapCompose",
    "std.Data.List.Distinct.Cover": "existence",
    "std.Data.List.Splits": "bounds",
    "category.Natural.Whiskering.Context.Laws": "precomposeIdentity",
    "category.Kan.Along.Prop": "leftUnique",
}
COVER = Path("libs/std/src/Data/List/Distinct/Cover.ref")
WHISKERING = Path("libs/category/src/Natural/Whiskering.ref")
LAWS = WHISKERING.with_suffix("") / "Context/Laws.ref"


def projection(destination, *, inline=False):
    destination.mkdir(parents=True, exist_ok=False)
    for package, modules in [("std", STD), ("category", CATEGORY)]:
        package_path = Path("libs") / package
        for name in sorted(modules):
            path = package_path / "src" / (name + ".ref")
            prefix = "" if name == "root" else name + "/"
            original = (ROOT / path).read_text()
            source = re.sub(r"^\\module (\w+)(?:\([^;{}]*?\))?;\n",
                            lambda m: m[0] if prefix + m[1] in modules else "", original, flags=re.M)
            (destination / path).parent.mkdir(parents=True, exist_ok=True)
            (destination / path).write_text(source)
        shutil.copyfile(ROOT / package_path / "ref.toml", destination / package_path / "ref.toml")
    (destination / "libs/ref.toml").write_text('[workspace]\npackages = ["std", "category"]\n')
    (destination / "scripts").mkdir()
    shutil.copyfile(ROOT / "scripts/check.py", destination / "scripts/check.py")
    for target, name in TARGETS.items():
        package, *module = target.split(".")
        source = destination / "libs" / package / "src" / ("/".join(module) + ".ref")
        with source.open("a") as file:
            file.write(f"\n\\infer {name};\n")
    if inline:
        parent = destination / WHISKERING
        child = destination / LAWS
        source = parent.read_text()
        assert source.count(r"  \module Laws;") == 1
        body = "".join("    " + line if line.strip() else line
                       for line in child.read_text().splitlines(keepends=True))
        parent.write_text(source.replace(r"  \module Laws;", "  \\module Laws {\n" + body + "  }"))
        child.unlink()


def check(label, checker, workspace, *scope, expected="accepted"):
    result = subprocess.run(
        [sys.executable, "scripts/check.py", "run", "--checker", str(checker), "--json",
         "--time-limit-seconds", "75", *scope], cwd=workspace, capture_output=True, text=True, timeout=105,
    )
    summary = json.loads(result.stdout)
    driver = json.loads(Path(summary["report"]).read_bytes())
    [job] = driver["jobs"]
    [attempt] = job["attempts"]
    report = json.loads(Path(attempt["report"]).read_bytes())
    log = Path(attempt["log"])
    assert report["outcome"] == expected, (label, summary, log.read_text())
    assert result.returncode == (0 if expected == "accepted" else 1), (label, summary)
    print(json.dumps(dict(
        case=label, outcome=expected, verified=len(report["verified_modules"]),
        fresh=report["checking"]["checked_steps"], restored=report["checking"]["restored_modules"],
        packages=report["checking"]["package_hits"], typed_imports=report["storage"]["environment_imports"],
        elapsed_seconds=summary["elapsed_seconds"], peak_rss_kib=report["execution"]["peak_rss_kib"],
        report=attempt["report"],
    )), flush=True)
    return report, log.with_suffix(".stdout").read_bytes(), log.read_text().replace(str(workspace), "<projection>")


def unchanged(label, checker, workspace, *scope, complete_restore=True):
    cold, cold_stdout, _ = check(label + "-first", checker, workspace, *scope)
    warm, warm_stdout, _ = check(label + "-warm", checker, workspace, *scope)
    assert cold["verified_modules"] == warm["verified_modules"]
    assert cold_stdout == warm_stdout and warm_stdout
    fresh = warm["checking"]["checked_steps"]
    assert warm["storage"]["environment_imports"] > 0
    assert fresh == 0 if complete_restore else fresh < cold["checking"]["checked_steps"]
    return warm, warm_stdout


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("checker", type=Path)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    checker, directory = args.checker.resolve(), args.directory.resolve()
    directory.mkdir(parents=True, exist_ok=False)
    external, inline, rejected = (directory / kind for kind in ("external", "inline", "rejected"))
    projection(external)
    composition, cover, splits, laws, kan = TARGETS
    for target in (composition, cover, splits):
        unchanged(target, checker, external, "--module", target, "--module-only")
    category, category_stdout = unchanged(laws, checker, external, "--module", laws, "--module-only")
    assert category["checking"]["package_hits"] >= 1
    unchanged(kan, checker, external, "--module", kan, "--module-only", complete_restore=False)
    external_whole, whole_stdout, _ = check("workspace-external", checker, external, "--scope", "all")
    projection(inline, inline=True)
    inlined, inline_stdout = unchanged("laws-inline", checker, inline, "--module", laws, "--module-only")
    assert inlined["verified_modules"] == category["verified_modules"] and inline_stdout == category_stdout
    inline_whole, inline_whole_stdout, _ = check("workspace-inline", checker, inline, "--scope", "all")
    assert inline_whole["verified_modules"] == external_whole["verified_modules"]
    assert inline_whole_stdout == whole_stdout

    projection(rejected)
    for workspace in (external, rejected):
        cover_source = workspace / COVER
        original = cover_source.read_text()
        call = "stepExistence head tail selected"
        assert original.count(call) == 1
        cover_source.write_text(original.replace(call, "stepExistence head tail head"))
    warm, _, warm_error = check("cover-type-error-warm", checker, external, "--module", cover, "--module-only", expected="rejected")
    cold, _, cold_error = check("cover-type-error-cold", checker, rejected, "--module", cover, "--module-only", expected="rejected")
    assert "types are not convertible" in warm_error
    assert warm_error == cold_error and warm["verified_modules"] == cold["verified_modules"]


if __name__ == "__main__":
    main()
