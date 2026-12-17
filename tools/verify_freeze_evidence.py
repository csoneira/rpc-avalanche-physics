"""Verify the frozen scalar/figure and literature-review evidence, not physics."""
import csv
import hashlib
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
EXPORT = ROOT / "docs/reports/axisymmetric_alpha_export_2026-12-16"
FIGURES = ROOT / "docs/reports/axisymmetric_alpha_figures_2026-12-17"
REVIEW = ROOT / "experimental_data/validation_review"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def within(root, rel):
    path = (root / rel).resolve()
    require(path.is_relative_to(root.resolve()) and path.is_file(), f"Missing/invalid path: {rel}")
    return path


def check_sha(path, expected, size=None):
    raw = path.read_bytes()
    require(size is None or len(raw) == size, f"Size mismatch: {path}")
    require(hashlib.sha256(raw).hexdigest() == expected, f"SHA-256 mismatch: {path}")


def check_blob(rel, expected):
    raw = within(ROOT, rel).read_bytes()
    # Use the exact Git SHA-1 object framing, independent of the checkout index.
    header = ("blob " + str(len(raw))).encode() + bytes([0])
    require(hashlib.sha1(header + raw).hexdigest() == expected, f"Git blob mismatch: {rel}")


def close(x, y):
    return math.isclose(x, y, rel_tol=1e-10, abs_tol=1e-10)


def main():
    source = load(EXPORT / "manifest.json")
    figures = load(FIGURES / "manifest.json")
    require(source["csv_sha256"] == figures["source_csv_sha256"] ==
            "e4437e8cae50ebd2dd07842acff6169caf700002400266d0a3168843d1971bdf",
            "CSV provenance mismatch")
    for folder, records in ((EXPORT, source["output_files"]), (FIGURES, figures["files"])):
        for name, info in records.items():
            check_sha(within(folder, name), info["sha256"], info["bytes"])
    with (EXPORT / "alpha_history.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    require(len(rows) == 213, "CSV row count")
    counts = {"coarse": 66, "fine": 66, "long": 71}
    for j, (tag, count) in enumerate(counts.items()):
        group = rows[j*71:(j+1)*71]
        peak = max(float(r["N"]) for r in group)
        qualifying, prior = True, 0.0
        for i, row in enumerate(group):
            require(row["run"] == tag and close(float(row["t_ns"]), i/2), "Time/run order")
            n, p, a, ion, loss, net, pop, nominal, reaction, f = [
                float(row[k]) for k in ("N", "drift_path_rate_m_s", "attachment_rate_s_inv",
                "ionization_rate_s_inv", "wall_loss_rate_s_inv", "net_reaction_rate_s_inv",
                "population_rate_s_inv", "alpha_nominal_m_inv", "alpha_reaction_m_inv", "F_reaction")]
            require(all(math.isfinite(v) for v in (n,p,a,ion,loss,net,pop,nominal,reaction,f))
                    and n > 0 and p > 0 and a >= 0 and ion >= 0, "Invalid scalar")
            scale = max(abs(ion)+abs(a)+abs(loss), 1)
            require(abs(net-ion+a) <= 1e-10*scale and abs(pop-net+loss) <= 1e-10*scale,
                    "Rate accounting")
            require(close(reaction, net/p) and close(f, reaction/nominal)
                    and close(float(row["alpha_population_m_inv"]), pop/p)
                    and close(float(row["eta_attachment_m_inv"]), a/p)
                    and close(float(row["alpha_ionization_m_inv"]), ion/p)
                    and 0 <= float(row["instantaneous_balance_residual"]) < 1e-10, "Coefficient accounting")
            ratio = float(row["loss_over_net_reaction"]) if row["loss_over_net_reaction"] else None
            if net > 0:
                require(ratio is not None and close(ratio, loss/net), "Loss ratio")
            qualifying = (qualifying and n/peak > 1e-6 and n > prior and net > 0
                          and ratio is not None and 0 <= ratio < .01)
            require(int(row["qualifying"]) == int(qualifying), "Branch flag")
            prior = n
        require(sum(int(r["qualifying"]) for r in group) == count, "Branch count")
    for name, info in figures["figures"].items():
        root = ET.parse(FIGURES / (name + ".svg")).getroot()
        require(root.tag == "{http://www.w3.org/2000/svg}svg", "SVG root")
        require(sum(e.get("class") == "saved" for e in root.iter()) == info["saved_markers"],
                "SVG marker count: " + name)
    require(len(figures["figures"]) == 8, "Figure count")
    print("Scalar and SVG evidence PASS: 213 states, 203 qualifying, 8 SVGs")

    decisions = load(REVIEW / "decisions.json")
    axis = load(REVIEW / "axis_review/manifest.json")
    inventory = load(REVIEW / "inventory.json")
    views = [v for a in decisions["gallery_approvals"] for v in a["views"]]
    require(len(views) == 51 and decisions["graphically_validated_overlay_views"] == 51
            and decisions["scientifically_accepted_datasets"] == 0
            and decisions["graphically_validated_datasets"] == 8, "Approval scope")
    refs = []
    for v in views:
        refs.extend([(v["display_path"], v["display_sha"]), (v["source_path"], v["source_sha"])])
    for a in decisions["decisions"]:
        require(not a["scientifically_accepted"], "Dataset decision acceptance changed")
        for d in a["datasets"]:
            require(not d["scientifically_accepted"], "Dataset acceptance changed")
            refs.extend((e["path"], e["sha"]) for e in d["evidence"])
    require(len(refs) == 110 and len(axis["records"]) == axis["paired_overlay_count"] == 51
            and axis["axis_approved"] == 51 and axis["scientifically_accepted"] == 0, "Axis review scope")
    approval = decisions["axis_gallery_approval"]
    require(decisions["axis_approved_overlay_views"] == approval["approved_count"] == 51
            and approval["reconstruction_count"] == 78 and not approval["scientifically_accepted"]
            and axis["approval"]["reviewed_gallery_commit"] == approval["reviewed_gallery_commit"]
            and len(approval["records"]) == 51, "User axis approval scope")
    for v, approved in zip(axis["records"], approval["records"]):
        require(v["axis_review_status"] == approved["axis_review_status"] == "approved_by_user"
                and all(v[k] == approved[k] for k in ("overlay_path", "overlay_sha", "source_path",
                                                        "source_sha", "reconstructions")), "Axis approval evidence changed")
        refs.extend([(v["overlay_path"], v["overlay_sha"]), (v["source_path"], v["source_sha"])])
        refs.extend((e["path"], e["sha"]) for e in v["reconstructions"])
    require(len(refs) == 290, "Axis reference count")
    require(len(inventory["graphics"]) == 210 and len(inventory["digitized_csv"]) == 256,
            "Historical inventory count")
    refs.extend((e["path"], e["sha"]) for e in inventory["graphics"] + inventory["digitized_csv"])
    for path, digest in sorted(set(refs)):
        check_blob(path, digest)
    print(f"Literature evidence PASS: {len(refs)} references ({len(set(refs))} unique), "
          "51 approved overlay views, 51 user-approved axis-review entries, zero scientifically accepted")
    print("No external source/physical validation claim.")


if __name__ == "__main__":
    main()
