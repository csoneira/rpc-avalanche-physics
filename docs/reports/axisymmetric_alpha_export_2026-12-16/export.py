#!/usr/bin/env python3
"""Validate and export pinned saved alpha histories; optionally plot that CSV.

Export uses only Python's standard library. Plot mode imports Matplotlib and
reads the validated CSV; no simulator, analyzer, NumPy fitting, or raw payloads.
"""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

SPECS = [
    ("coarse", "growth_9kvcm_extended", .0025, 48, 500,
     "AXISYM-016-20261216T091046",
     "cb2f5832722734a82d2bb09f50df14a5a6fead29fe23184a002c588dfbe9bf58",
     "d83de74fefac17d297ac52ad3241f40222d84385dd689cb23d7a9dda8787079c", 66),
    ("fine", "growth_9kvcm_extended_axial2", .0025, 48, 1000,
     "AXISYM-017-20261216T095924",
     "1acf4435c25927cd74def91c288147314362aa7f4adfb536cd09934637adb25d",
     "0a3fe2bf228176278e1d4716373be2612d19d4fa841daedf7000d88a9121fb40", 66),
    ("long", "growth_9kvcm_gap35", .0035, 48, 700,
     "AXISYM-019-20261216T113128",
     "84c7b66ddfaed414dc39f8687642a59d4ca274407ef6f0625a3d52b383f2e825",
     "89a185fc003d0fe4d589c1c5f36d918e2e48c86c635e1e559f30c23cc49c5136", 71),
]
NOMINAL = 8302.722482048692
FIELDS = [
    "run", "case", "gap_m", "nr", "nz", "Eapp_V_m", "t_ns", "N",
    "sampled_peak_N", "z_centroid_m", "anode_distance_m",
    "drift_path_rate_m_s", "ionization_rate_s_inv",
    "attachment_rate_s_inv", "net_reaction_rate_s_inv",
    "wall_loss_rate_s_inv", "population_rate_s_inv", "alpha_nominal_m_inv",
    "alpha_ionization_m_inv", "eta_attachment_m_inv", "alpha_reaction_m_inv",
    "alpha_population_m_inv", "F_reaction", "loss_over_net_reaction",
    "instantaneous_balance_residual", "qualifying",
]
NUMERIC = FIELDS[2:-1]
SOURCE_FILES = [
    "fonte1996/software/analyze_axisymmetric_growth.py",
    "fonte1996/software/analyze_axisymmetric_geometry_law.py",
    "fonte1996/software/analyze_axisymmetric_reduced.py",
]
COLORS = {"coarse": "#1769aa", "fine": "#d1495b", "long": "#16825d"}
MODELS = {
    "M3": (9.907066e7, .4999299, 0., 0., 0.),
    "floor": (4608010., 1.042992, .5975159, 0., 0.),
    "fixed k": (6389868., .9264774, .5371007, .173553, 4.809651),
    "free k": (6185623., .9305072, .5456707, .5788864, 8.341687),
}
TRAIN_RECT = (6.131353e7, .0003141828, .002878639)
M3_OLD = (2.9152e7, .767481)


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def close(a, b, scale=1.):
    return math.isfinite(a) and math.isfinite(b) and abs(a-b) <= 1e-10*max(scale, abs(a), abs(b))


def finite(row, key):
    value = row.get(key)
    if not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError("missing/nonfinite " + key)
    return float(value)


def nullable_check(row, key, expected, scale):
    actual = row.get(key)
    if expected is None:
        if actual is not None:
            raise ValueError(key + " must be undefined")
    elif actual is None or not close(float(actual), expected, scale):
        raise ValueError(key + " identity mismatch")


def branch_flags(rows):
    peak = max(float(r["N"]) for r in rows)
    flags, prior = [], None
    open_branch = True
    for r in rows:
        n, t = float(r["N"]), float(r["t_ns"])
        f, loss = r.get("F_reaction"), r.get("loss_over_net_reaction")
        ok = (n > 0 and n/peak > 1e-6 and f is not None and loss is not None
              and float(r["net_reaction_rate_s_inv"]) > 0
              and 0 <= float(loss) < .01 and math.isfinite(float(f))
              and math.isfinite(float(loss))
              and (prior is None or (n > prior[1] and t > prior[0])))
        if open_branch and ok:
            flags.append(1)
            prior = (t, n)
        else:
            open_branch = False
            flags.append(0)
    return flags


def validate_run(root, spec):
    tag, case, gap, nr, nz, directory, gh, ch, expected_branch = spec
    gp = root/directory/"growth-analysis.json"
    cp = root/directory/"charge-analysis.json"
    if not gp.is_file() or not cp.is_file():
        raise FileNotFoundError("missing pinned input for " + tag)
    got_gh, got_ch = sha(gp), sha(cp)
    if got_gh != gh or got_ch != ch:
        raise ValueError("SHA-256 mismatch for " + tag)
    g, c = json.loads(gp.read_text()), json.loads(cp.read_text())
    if (g.get("schema_version") != 1 or g.get("data_kind") != "synthetic_test"
            or g.get("case") != case or c.get("schema_version") != 1
            or c.get("complete") is not True or len(c.get("cases", [])) != 1
            or c["cases"][0].get("name") != case
            or c["cases"][0].get("status") != "completed"
            or c.get("manifest_sha256") != g.get("input_manifest_sha256")):
        raise ValueError("schema/provenance mismatch for " + tag)
    hist, charges = g.get("history", []), c["cases"][0].get("history", [])
    if len(hist) != 71 or len(charges) != 71:
        raise ValueError("expected 71 paired states for " + tag)
    peak = finite(g, "sampled_peak_N")
    if not close(peak, max(finite(r, "N") for r in hist), peak):
        raise ValueError("sampled peak mismatch for " + tag)
    rows = []
    previous_t = None
    for i, (h, q) in enumerate(zip(hist, charges)):
        expected_t = i*.5
        t = finite(h, "t_ns")
        qt = finite(q, "t_ns")
        if abs(t-expected_t) > 1e-9 or abs(qt-expected_t) > 1e-9 or abs(t-qt) > 1e-9:
            raise ValueError("time grid mismatch for " + tag)
        if previous_t is not None and t <= previous_t:
            raise ValueError("nonchronological history for " + tag)
        previous_t = t
        n = finite(h, "N")
        qn = finite(q, "N")
        if n <= 0 or abs(n-qn) > 1e-12*max(abs(n), abs(qn)):
            raise ValueError("paired population mismatch for " + tag)
        nominal = finite(h, "alpha_nominal_m_inv")
        if abs(nominal-NOMINAL) > 1e-10*NOMINAL:
            raise ValueError("nominal coefficient mismatch for " + tag)
        drift = finite(h, "drift_path_rate_m_s")
        ion = finite(h, "ionization_rate_s_inv")
        attach = finite(h, "attachment_rate_s_inv")
        net = finite(h, "net_reaction_rate_s_inv")
        pop = finite(h, "population_rate_s_inv")
        wall_parts = h.get("wall_loss_rates_s_inv")
        if not isinstance(wall_parts, list) or len(wall_parts) != 3:
            raise ValueError("wall-loss components missing for " + tag)
        wall_parts = [float(v) for v in wall_parts]
        if not all(math.isfinite(v) for v in wall_parts):
            raise ValueError("nonfinite wall loss for " + tag)
        loss = sum(wall_parts)
        scale = max(abs(ion)+abs(attach)+abs(loss), 1.)
        if drift <= 0 or ion < 0 or attach < 0 or not close(net, ion-attach, scale) or not close(pop, net-loss, scale):
            raise ValueError("rate identity mismatch for " + tag)
        residual = finite(h, "instantaneous_balance_residual")
        if residual < 0 or residual >= 1e-10:
            raise ValueError("instantaneous residual outside contract for " + tag)
        ar = net/drift
        ap = pop/drift
        f = ar/nominal if nominal > 0 else None
        ratio = loss/net if net > 0 else None
        coeff_scale = max(abs(nominal), 1.)
        nullable_check(h, "alpha_reaction_m_inv", ar, coeff_scale)
        nullable_check(h, "alpha_population_m_inv", ap, coeff_scale)
        nullable_check(h, "F_reaction", f, 1.)
        nullable_check(h, "loss_over_net_reaction", ratio, 1.)
        z = finite(q, "z_centroid_m")
        d = gap-z
        if not (0 < d < gap):
            raise ValueError("centroid outside gap for " + tag)
        row = {
            "run": tag, "case": case, "gap_m": gap, "nr": nr, "nz": nz,
            "Eapp_V_m": 900000., "t_ns": t, "N": n, "sampled_peak_N": peak,
            "z_centroid_m": z, "anode_distance_m": d,
            "drift_path_rate_m_s": drift, "ionization_rate_s_inv": ion,
            "attachment_rate_s_inv": attach, "net_reaction_rate_s_inv": net,
            "wall_loss_rate_s_inv": loss, "population_rate_s_inv": pop,
            "alpha_nominal_m_inv": nominal,
            "alpha_ionization_m_inv": ion/drift, "eta_attachment_m_inv": attach/drift,
            "alpha_reaction_m_inv": ar, "alpha_population_m_inv": ap,
            "F_reaction": f, "loss_over_net_reaction": ratio,
            "instantaneous_balance_residual": residual,
        }
        rows.append(row)
    if abs(rows[0]["N"]-100.) > 1e-10 or abs(float(hist[0]["F_reaction"])-1.) > 1e-12:
        raise ValueError("initial seed contract mismatch for " + tag)
    flags = branch_flags(hist)
    if sum(flags) != expected_branch:
        raise ValueError("qualifying count mismatch for " + tag)
    for r, flag in zip(rows, flags):
        r["qualifying"] = flag
    return rows, {"growth": got_gh, "charge": got_ch, "rows": len(rows), "qualifying": sum(flags)}


def write_csv(rows, path):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: ("" if row.get(k) is None else row[k]) for k in FIELDS})
    reread = list(csv.DictReader(path.open(newline="", encoding="utf-8")))
    if len(reread) != 213 or len({(r["run"], r["t_ns"]) for r in reread}) != 213:
        raise ValueError("CSV round-trip row identity failed")
    counts = {tag: sum(int(r["qualifying"]) for r in reread if r["run"] == tag)
              for tag, *_ in SPECS}
    if counts != {"coarse": 66, "fine": 66, "long": 71}:
        raise ValueError("CSV qualifying counts failed")
    for src, dst in zip(rows, reread):
        for key in FIELDS[2:-1]:
            if src.get(key) is None:
                if dst[key] != "": raise ValueError("CSV null round-trip failed")
            elif not close(float(dst[key]), float(src[key]), abs(float(src[key]))):
                raise ValueError("CSV numeric round-trip failed: " + key)


def manifest_and_readme(out, input_hashes):
    sources = {p: sha(Path(p)) for p in SOURCE_FILES}
    csv_path = out/"alpha_history.csv"
    manifest = {
        "schema_version": 1,
        "data_kind": "synthetic_test",
        "input_sha256": input_hashes,
        "schema_source_sha256": sources,
        "export_script_sha256": sha(out/"export.py"),
        "csv_sha256": sha(csv_path),
        "csv_bytes": csv_path.stat().st_size,
        "row_count": 213,
        "qualifying_rows": {"coarse": 66, "fine": 66, "long": 71},
        "derived_columns": ["anode_distance_m", "wall_loss_rate_s_inv", "alpha_ionization_m_inv", "eta_attachment_m_inv"],
        "reference": "Paulo Fonte (1996), DOI 10.1109/23.502307",
        "limitations": ["Saved synthetic transport observations only; no interpolation or fabricated times.", "The 43 ns continuation remains charge-only; these exported growth histories end at 35 ns.", "No experimental validation or new physical inference is claimed."],
    }
    (out/"manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True)+"\n")
    (out/"README.md").write_text("""# Axisymmetric alpha-history export\n\nThis package exports the 213 saved scalar states from the coarse, fine and long synthetic 9 kV/cm histories. It contains no raw density arrays. The CSV preserves all 71 half-nanosecond observations per run and the initial contiguous reaction-dominated branch flag (66, 66 and 71 rows).\n\n`export.py --phase all --evidence-root PATH --output PATH` rechecks the six pinned JSON hashes, validates scalar identities, writes the full-precision CSV, and creates the figures. `--phase export` writes only the CSV and metadata; `--phase plot` consumes the CSV only. Python standard library is used for validation/export; plot mode requires the already-installed Matplotlib. No solver, analyzer or NPZ payload is read.\n\nCSV units are encoded in each column name: populations are electron counts, distances are metres, rates are s^-1, alpha/eta are m^-1, and time is ns. `alpha_ionization_m_inv=I/P`, `eta_attachment_m_inv=A/P`, `anode_distance_m=gap-z_centroid`, and `wall_loss_rate_s_inv` is the sum of the three stored wall-loss rates. Remaining coefficient/population fields retain their validated saved values.\n\nFigures show saved markers; connecting lines are visual guides. Frozen model overlays use rounded published parameters and are descriptive evaluations at observed states, not fits or trajectory/charge predictions. The early M3 curve is supported only through 25 ns. The training rectangle uses marginal ranges and does not establish joint support. Histories are synthetic and end at 35 ns; the separate continuation ends at 43 ns with collection unverified. No experimental validation is implied.\n\nScientific attribution: Paulo Fonte (1996), DOI [10.1109/23.502307](https://doi.org/10.1109/23.502307).\n""")
    return manifest


def load_csv(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def predict(n, d, pars):
    nc, b, floor, c, k = pars
    s = 1./(1.+(n/nc)**b)
    if c == 0:
        return floor+(1.-floor)*s
    return floor+(1.-floor)*s+c*(n/1e7)*math.exp(-k*d/.001)


def plot_all(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rows = load_csv(out/"alpha_history.csv")
    data = {tag: [r for r in rows if r["run"] == tag] for tag, *_ in SPECS}
    labels = {"coarse": "Coarse 48×500", "fine": "Fine 48×1000", "long": "Long gap 48×700"}
    def save(fig, name):
        fig.savefig(out/(name+".png"), dpi=180, bbox_inches="tight")
        fig.savefig(out/(name+".svg"), bbox_inches="tight")
        plt.close(fig)
    # 1. Alpha versus time, with all saved states.
    fig, ax = plt.subplots(figsize=(8.2, 5.0))
    for tag in data:
        rr=data[tag]; x=[float(r["t_ns"]) for r in rr]; y=[float(r["alpha_reaction_m_inv"])/1000 for r in rr]
        ax.plot(x,y,"o-",ms=3,lw=1,color=COLORS[tag],label=labels[tag])
        if tag != "long":
            ax.axvline(33,color=COLORS[tag],ls=":",lw=1,alpha=.7)
    ax.axhline(NOMINAL/1000,color="black",ls="--",lw=1,label="Nominal field coefficient")
    ax.set(xlabel="Time (ns)",ylabel=r"Net-reaction coefficient $\alpha_{reaction}$ (mm$^{-1}$)",title="Saved alpha histories; dotted lines mark first excluded short-gap state")
    ax.legend(fontsize=8); ax.grid(alpha=.2); save(fig,"alpha_time")
    # 2. Log population with early frozen M3 and stated support.
    fig, ax = plt.subplots(figsize=(8.2,5.0))
    for tag in data:
        rr=[r for r in data[tag] if int(r["qualifying"])]; x=[float(r["N"]) for r in rr]; y=[float(r["F_reaction"]) for r in rr]
        ax.plot(x,y,"o-",ms=3,lw=1,color=COLORS[tag],label=labels[tag])
    xmin=100.; xmax=max(float(r["N"]) for r in rows); support_n=6.574243e6
    grid=[10**(math.log10(xmin)+(math.log10(xmax)-math.log10(xmin))*i/300) for i in range(301)]
    vals=[1/(1+(n/M3_OLD[0])**M3_OLD[1]) for n in grid]
    ax.plot([n for n in grid if n<=support_n],[v for n,v in zip(grid,vals) if n<=support_n],"k-",lw=1.5,label="Frozen AXISYM-015 M3 (through 25 ns)")
    ax.plot([n for n in grid if n>=support_n],[v for n,v in zip(grid,vals) if n>=support_n],"k--",lw=1.2,label="M3 extrapolation")
    ax.set_xscale("log"); ax.set(xlabel="Population N (electrons; log scale)",ylabel="F (dimensionless)",title="Reaction-dominated saved branches and frozen early M3")
    ax.legend(fontsize=8); ax.grid(alpha=.2,which="both"); save(fig,"F_population_log")
    # 3. Linear population, all points with open markers beyond branch.
    fig, ax = plt.subplots(figsize=(8.2,5.0))
    for tag in data:
        rr=data[tag]; x=[float(r["N"]) for r in rr]; y=[float(r["F_reaction"]) for r in rr]; q=[int(r["qualifying"]) for r in rr]
        ax.plot(x,y,"-",lw=.8,color=COLORS[tag],alpha=.65)
        ax.scatter([a for a,b in zip(x,q) if b],[a for a,b in zip(y,q) if b],s=20,color=COLORS[tag],label=labels[tag]+" qualifying")
        ax.scatter([a for a,b in zip(x,q) if not b],[a for a,b in zip(y,q) if not b],s=22,facecolors="none",edgecolors=COLORS[tag],label=labels[tag]+" excluded")
    ax.set(xlabel="Population N (electrons)",ylabel="F (dimensionless)",title="All saved coefficient observations; open markers are outside initial branch")
    ax.legend(fontsize=7,ncol=2); ax.grid(alpha=.2); save(fig,"F_population_linear")
    # 4. Geometry distance.
    fig, ax = plt.subplots(figsize=(8.2,5.0))
    for tag in data:
        rr=[r for r in data[tag] if int(r["qualifying"])]; ax.plot([float(r["anode_distance_m"])*1000 for r in rr],[float(r["F_reaction"]) for r in rr],"o-",ms=3,lw=1,color=COLORS[tag],label=labels[tag])
    ax.set(xlabel="Charge-centroid distance to anode d (mm)",ylabel="F (dimensionless)",title="Observed reaction-dominated coefficient versus geometry")
    ax.legend(fontsize=8); ax.grid(alpha=.2); save(fig,"F_anode_distance")
    # 5. All coefficient rates, one panel per run; negatives preserved.
    fig, axes=plt.subplots(3,1,figsize=(9,10),sharex=True)
    coeffs=[("alpha_ionization_m_inv",r"$\alpha_i$"),("eta_attachment_m_inv",r"$\eta_a$"),("alpha_reaction_m_inv",r"$\alpha_{reaction}$"),("alpha_population_m_inv",r"$\alpha_{population}$")]
    for ax,tag in zip(axes,data):
        rr=data[tag]; tt=[float(r["t_ns"]) for r in rr]
        for key,label in coeffs: ax.plot(tt,[float(r[key])/1000 for r in rr],"o-",ms=2.5,lw=.9,label=label)
        ax.axhline(0,color="black",lw=.6); ax.set_ylabel("mm$^{-1}$"); ax.set_title(labels[tag]); ax.grid(alpha=.2)
    axes[0].legend(ncol=4,fontsize=8); axes[-1].set_xlabel("Time (ns)"); fig.suptitle("Saved rate coefficients (negative population coefficient retained)"); fig.tight_layout(); save(fig,"rate_coefficients")
    # 6. Observed states only, colored by F.
    fig, axes=plt.subplots(1,3,figsize=(12,4),sharey=True)
    sc=None
    for ax,tag in zip(axes,data):
        rr=data[tag]; sc=ax.scatter([float(r["anode_distance_m"])*1000 for r in rr],[float(r["N"]) for r in rr],c=[float(r["F_reaction"]) for r in rr],s=24,cmap="viridis",edgecolors="none")
        ax.set_yscale("log"); ax.set_title(labels[tag]); ax.set_xlabel("d (mm)"); ax.grid(alpha=.2,which="both")
    axes[0].set_ylabel("N (electrons; log scale)"); fig.colorbar(sc,ax=list(axes),label="F (dimensionless)"); fig.suptitle("Saved observations only; no interpolated surface"); save(fig,"F_N_d")
    # 7. Frozen descriptive model evaluations at observed states.
    fig, axes=plt.subplots(3,1,figsize=(9,10),sharex=True)
    styles={"M3":"--","floor":":","fixed k":"-.","free k":"-"}
    for ax,tag in zip(axes,data):
        rr=[r for r in data[tag] if int(r["qualifying"])]; times=[float(r["t_ns"]) for r in rr]
        obs=[float(r["F_reaction"]) for r in rr]; ax.plot(times,obs,"o",ms=3,color=COLORS[tag],label="Observed F")
        for name,p in MODELS.items(): ax.plot(times,[predict(float(r["N"]),float(r["anode_distance_m"]),p) for r in rr],styles[name],lw=1,label=name)
        inside=[float(r["N"])<=TRAIN_RECT[0] and TRAIN_RECT[1]<=float(r["anode_distance_m"])<=TRAIN_RECT[2] for r in rr]
        outside_t=[t for t,b in zip(times,inside) if not b]
        if outside_t: ax.scatter(outside_t,[obs[i] for i,b in enumerate(inside) if not b],marker="x",s=30,color="black",label="Outside marginal training rectangle")
        ax.set_ylabel("F"); ax.set_title(labels[tag]); ax.grid(alpha=.2)
    axes[-1].set_xlabel("Time (ns; observed states)"); axes[0].legend(ncol=3,fontsize=7)
    fig.suptitle("Frozen rounded models evaluated at observed N,d; descriptive, not trajectory predictions\nMarginal training ranges: N ≤ 6.131353×10⁷, d = 0.314–2.879 mm")
    fig.tight_layout(); save(fig,"frozen_models")
    return matplotlib.__version__


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--phase",choices=("all","export","plot"),default="all")
    p.add_argument("--evidence-root",type=Path,required=True,help="external AXISYM evidence directory containing run folders")
    p.add_argument("--output",type=Path,required=True,help="new output directory; export/all refuse existing directory")
    a=p.parse_args(); out=a.output
    if a.phase in ("all","export"):
        if out.exists(): raise FileExistsError(out)
        out.mkdir(parents=True)
        rows=[]; hashes={}
        for spec in SPECS:
            rr,hh=validate_run(a.evidence_root,spec); rows.extend(rr); hashes[spec[0]]=hh
        (out/"export.py").write_bytes(Path(__file__).read_bytes())
        write_csv(rows,out/"alpha_history.csv")
        for spec in SPECS:
            d=a.evidence_root/spec[5]
            if sha(d/"growth-analysis.json")!=spec[6] or sha(d/"charge-analysis.json")!=spec[7]:
                raise ValueError("input changed during export: "+spec[0])
        manifest=manifest_and_readme(out,hashes)
        if a.phase=="all":
            version=plot_all(out); manifest["plot_library"]={"name":"Matplotlib","version":version}
            manifest["figures"]={n:{"png_sha256":sha(out/(n+".png")),"svg_sha256":sha(out/(n+".svg"))} for n in ("alpha_time","F_population_log","F_population_linear","F_anode_distance","rate_coefficients","F_N_d","frozen_models")}
            (out/"manifest.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
    else:
        if not (out/"alpha_history.csv").is_file(): raise FileNotFoundError("validated CSV not found")
        version=plot_all(out)
        manifest=json.loads((out/"manifest.json").read_text())
        manifest["plot_library"]={"name":"Matplotlib","version":version}
        manifest["figures"]={n:{"png_sha256":sha(out/(n+".png")),"svg_sha256":sha(out/(n+".svg"))} for n in ("alpha_time","F_population_log","F_population_linear","F_anode_distance","rate_coefficients","F_N_d","frozen_models")}
        (out/"manifest.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")


if __name__=="__main__": main()
