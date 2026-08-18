"""Rebuild the TAYA-STEPS simulated preference model.

This script creates demonstration data only. It does not use TAYA participant data.
Published evidence is used to justify candidate attributes and cautious directional
assumptions only. Coefficient magnitudes below are synthetic and must be replaced
with the registered Study 2 analysis before any research interpretation.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "data"
OUT.mkdir(parents=True, exist_ok=True)
SEED = 240826
rng = np.random.default_rng(SEED)

levels = {
    "wait": ["3 days", "1 week", "2 weeks", "4 weeks"],
    "mode": ["Telephone", "Secure video", "Face-to-face", "Choice of video or face-to-face"],
    "provider": [
        "Trained youth / mental health support worker",
        "Allied mental health practitioner",
        "Provisional psychologist under supervision",
        "Registered psychologist / mental health clinician",
    ],
    "parent": [
        "Young person and provider agree what is shared",
        "Parent joins first contact and receives agreed summary",
        "Parent joins first contact and 6-week review",
        "Parent joins scheduled pathway contacts",
    ],
    "contacts": ["0", "1", "2", "4"],
    "cost": ["0", "25", "75", "150"],
}
wait_weeks = {"3 days": 3 / 7, "1 week": 1, "2 weeks": 2, "4 weeks": 4}

# DEMONSTRATION PARAMETERS. These are not literature estimates.
true = {
    "youth": {
        "Intercept": 0.45,
        "wait_weeks": -0.14,
        "cost25": -0.075,
        "mode_Secure video": 0.12,
        "mode_Face-to-face": 0.22,
        "mode_Choice of video or face-to-face": 0.30,
        "provider_Allied mental health practitioner": 0.05,
        "provider_Provisional psychologist under supervision": 0.10,
        "provider_Registered psychologist / mental health clinician": 0.20,
        "parent_Parent joins first contact and receives agreed summary": -0.04,
        "parent_Parent joins first contact and 6-week review": -0.17,
        "parent_Parent joins scheduled pathway contacts": -0.38,
        "contacts_1": 0.10,
        "contacts_2": 0.18,
        "contacts_4": 0.09,
    },
    "parent": {
        "Intercept": 0.62,
        "wait_weeks": -0.11,
        "cost25": -0.060,
        "mode_Secure video": 0.06,
        "mode_Face-to-face": 0.16,
        "mode_Choice of video or face-to-face": 0.20,
        "provider_Allied mental health practitioner": 0.11,
        "provider_Provisional psychologist under supervision": 0.16,
        "provider_Registered psychologist / mental health clinician": 0.29,
        "parent_Parent joins first contact and receives agreed summary": 0.15,
        "parent_Parent joins first contact and 6-week review": 0.29,
        "parent_Parent joins scheduled pathway contacts": 0.22,
        "contacts_1": 0.08,
        "contacts_2": 0.17,
        "contacts_4": 0.12,
    },
}


def logistic(x):
    return 1 / (1 + np.exp(-x))


def design_from_codes(codes):
    wait_vals = np.array([3 / 7, 1, 2, 4], dtype=float)
    cost_vals = np.array([0, 1, 3, 6], dtype=float)
    cols = [wait_vals[codes[:, 0]], cost_vals[codes[:, 5]]]
    names = ["wait_weeks", "cost25"]
    for j, col in enumerate(["mode", "provider", "parent", "contacts"], start=1):
        for level_index, level_name in enumerate(levels[col][1:], start=1):
            cols.append((codes[:, j] == level_index).astype(float))
            names.append(f"{col}_{level_name}")
    return np.column_stack(cols), names


def beta_vector(parameters, names):
    return np.array([parameters.get(name, 0.0) for name in names], dtype=float)


def codes_to_frame(codes, prefix=""):
    out = {}
    keys = ["wait", "mode", "provider", "parent", "contacts", "cost"]
    for j, key in enumerate(keys):
        out[f"{prefix}{key}"] = np.array(levels[key], dtype=object)[codes[:, j]]
    return pd.DataFrame(out)


def design_matrix(df):
    out = pd.DataFrame(index=df.index)
    out["wait_weeks"] = df["wait"].map(wait_weeks).astype(float)
    out["cost25"] = df["cost"].astype(float) / 25.0
    for col in ["mode", "provider", "parent", "contacts"]:
        for level_name in levels[col][1:]:
            out[f"{col}_{level_name}"] = (df[col] == level_name).astype(float)
    return out


n_dyads, tasks = 1500, 8
n = n_dyads * tasks
A = rng.integers(0, 4, size=(n, 6))
B = rng.integers(0, 4, size=(n, 6))
XA, names = design_from_codes(A)
XB, _ = design_from_codes(B)
dyad_ids = np.repeat(np.arange(n_dyads), tasks)
task_ids = np.tile(np.arange(tasks), n_dyads)
family = rng.normal(0, 0.32, size=n_dyads)[dyad_ids]
respondent_effects = {
    "youth": rng.normal(0, 0.28, size=n_dyads)[dyad_ids],
    "parent": rng.normal(0, 0.28, size=n_dyads)[dyad_ids],
}

frames = []
for group in ["youth", "parent"]:
    b = beta_vector(true[group], names)
    p_choose_a = logistic((XA @ b) - (XB @ b))
    choose_a = rng.random(n) < p_choose_a
    C = np.where(choose_a[:, None], A, B)
    XC, _ = design_from_codes(C)
    eta = true[group]["Intercept"] + XC @ b + family + respondent_effects[group]
    accept = (rng.random(n) < logistic(eta)).astype(int)
    g = pd.DataFrame(
        {"dyad": dyad_ids, "task": task_ids, "group": group, "choiceA": choose_a.astype(int), "accept": accept}
    )
    g = pd.concat([g, codes_to_frame(A, "A_"), codes_to_frame(B, "B_"), codes_to_frame(C, "C_")], axis=1)
    frames.append(g)
dce = pd.concat(frames, ignore_index=True)

# Shared holdout profile for secondary matched-dyad joint willingness.
H = rng.integers(0, 4, size=(n_dyads, 6))
XH, _ = design_from_codes(H)
hold = pd.concat([pd.DataFrame({"dyad": np.arange(n_dyads)}), codes_to_frame(H)], axis=1)
shared = rng.normal(0, 0.36, size=n_dyads)
for group in ["youth", "parent"]:
    b = beta_vector(true[group], names)
    eta = true[group]["Intercept"] + XH @ b + shared + rng.normal(0, 0.30, size=n_dyads)
    hold[f"{group}_accept"] = (rng.random(n_dyads) < logistic(eta)).astype(int)
hold["joint_accept"] = hold["youth_accept"] * hold["parent_accept"]


def fit_accept(group):
    g = dce[dce.group == group].copy()
    prof = pd.DataFrame({k: g[f"C_{k}"].values for k in levels})
    X = sm.add_constant(design_matrix(prof), has_constant="add")
    return sm.GLM(g["accept"].values, X, family=sm.families.Binomial()).fit(
        cov_type="cluster", cov_kwds={"groups": g["dyad"].values}
    )


models = {"youth": fit_accept("youth"), "parent": fit_accept("parent")}
Xj = sm.add_constant(design_matrix(hold[list(levels.keys())]), has_constant="add")
models["joint"] = sm.GLM(hold.joint_accept.values, Xj, family=sm.families.Binomial()).fit()

model_json = {
    "meta": {
        "version": "demo-0.1.0",
        "seed": SEED,
        "dyads": n_dyads,
        "tasks_per_person": tasks,
        "status": "SIMULATED DEMONSTRATION MODEL",
        "warning": "All coefficients and predicted probabilities are simulated. They are not TAYA Study 2 results and must not be used for clinical, commissioning or funding decisions.",
        "coding": "Dummy coding with Telephone, trained youth / mental health support worker, youth-provider agreed sharing, and zero additional contacts as reference levels. Wait is entered in weeks and family cost in units of AUD25.",
    },
    "levels": levels,
    "wait_weeks": wait_weeks,
    "models": {},
}
for name, fitted in models.items():
    params = fitted.params
    cov = fitted.cov_params()
    terms = list(params.index)
    model_json["models"][name] = {
        "terms": terms,
        "beta": [float(params[t]) for t in terms],
        "se": [float(fitted.bse[t]) for t in terms],
        "covariance": [[float(cov.loc[a, b]) for b in terms] for a in terms],
        "n": int(fitted.nobs),
    }

with open(OUT / "model.json", "w", encoding="utf-8") as f:
    json.dump(model_json, f, indent=2)

# Stage 1 models are retained for method demonstration, not used by the public pathway calculator.
stage = {}
D = pd.DataFrame(XA - XB, columns=names)
XD = sm.add_constant(D, has_constant="add")
for group in ["youth", "parent"]:
    g = dce[dce.group == group]
    fitted = sm.GLM(g.choiceA.values, XD, family=sm.families.Binomial()).fit(
        cov_type="cluster", cov_kwds={"groups": g.dyad.values}
    )
    stage[group] = {
        "terms": list(fitted.params.index),
        "beta": [float(x) for x in fitted.params],
        "se": [float(x) for x in fitted.bse],
    }
with open(OUT / "stage1_model.json", "w", encoding="utf-8") as f:
    json.dump(stage, f, indent=2)

summary = {
    "seed": SEED,
    "dyads": n_dyads,
    "dce_tasks_per_person": tasks,
    "stage1_records": n_dyads * tasks * 2,
    "stage2_records": n_dyads * tasks * 2,
    "holdout_dyads": n_dyads,
    "mean_acceptance_youth": float(dce[dce.group == "youth"].accept.mean()),
    "mean_acceptance_parent": float(dce[dce.group == "parent"].accept.mean()),
    "mean_joint_holdout": float(hold.joint_accept.mean()),
}
with open(OUT / "simulation_summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
dce.head(80).to_csv(OUT / "simulated_task_sample.csv", index=False)
hold.head(80).to_csv(OUT / "simulated_holdout_sample.csv", index=False)

print(json.dumps(summary, indent=2))
