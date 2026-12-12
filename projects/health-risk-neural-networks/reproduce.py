"""Check the aggregate results, or repeat the original MLP experiment locally.

python reproduce.py
python reproduce.py --data /path/to/Health_Risk_Tiers.csv
"""
import argparse
import csv
from pathlib import Path
from math import isclose

RESULTS = Path(__file__).resolve().parent / "results"
ARCHITECTURES = {"16": (16,), "32": (32,), "32-16": (32, 16), "64": (64,)}
SEED = 42


def read_counts():
    with (RESULTS / "test_confusion.csv").open(encoding="utf-8") as fp:
        rows = list(csv.DictReader(fp))
    if [r["actual_tier"] for r in rows] != list("0123"):
        raise ValueError("Expected one row per tier, ordered from 0 to 3")
    counts = [[int(row[f"pred_{i}"]) for i in range(4)] for row in rows]
    if any(n < 0 for row in counts for n in row):
        raise ValueError("Counts must be non-negative")
    return counts


def metrics(counts):
    """Rows are known tiers and columns are predictions. Zero division scores 0."""
    rows = []
    for i, row in enumerate(counts):
        hits, support = row[i], sum(row)
        predicted = sum(r[i] for r in counts)
        rows.append(dict(tier=i, correct=hits, cases=support,
                         precision=hits / predicted if predicted else 0.0,
                         recall=hits / support if support else 0.0,
                         f1=2 * hits / (predicted + support) if predicted + support else 0.0))
    total = sum(r["cases"] for r in rows)
    correct = sum(r["correct"] for r in rows)
    if total == 0:
        raise ValueError("Empty matrix")
    return rows, dict(n=total, correct=correct, accuracy=correct / total,
                      macro_f1=sum(r["f1"] for r in rows) / len(rows),
                      majority=max(r["cases"] for r in rows) / total)


def validation_scores():
    with (RESULTS / "validation.csv").open(encoding="utf-8") as fp:
        return {row["model"]: tuple(float(row[key]) for key in
                ("train_accuracy", "validation_accuracy", "validation_macro_f1"))
                for row in csv.DictReader(fp)}


def prepare(path):
    """Use the original 60/20/20 split and fit scaling only on the outer training set."""
    import pandas as pd
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler

    frame = pd.read_csv(path)
    if frame.shape != (1500, 19) or "Risk_Tier" not in frame or frame.isna().any().any():
        raise ValueError("Expected the complete, original course table in its original order.")
    X, y = frame.drop(columns="Risk_Tier"), frame["Risk_Tier"]
    if y.value_counts().to_dict() != {0: 780, 1: 390, 2: 210, 3: 120}:
        raise ValueError("Class counts do not match the assignment.")
    xtr, temp, ytr, labels = train_test_split(X, y, test_size=.4, stratify=y, random_state=SEED)
    xval, xtest, yval, ytest = train_test_split(temp, labels, test_size=.5,
                                                stratify=labels, random_state=SEED)
    scaler = StandardScaler().fit(xtr)
    return ((scaler.transform(xtr), ytr), (scaler.transform(xval), yval),
            (scaler.transform(xtest), ytest))


def compare(train, validation):
    """Keep the fitted estimators. Select by validation macro F1 before testing."""
    import warnings
    from sklearn.exceptions import ConvergenceWarning
    from sklearn.metrics import f1_score
    from sklearn.neural_network import MLPClassifier

    X, y = train
    Xval, yval = validation
    candidates = {**ARCHITECTURES, "16-early": (16,)}
    models, scores = {}, {}
    for name, layers in candidates.items():
        model = MLPClassifier(hidden_layer_sizes=layers, activation="relu",
                              solver="adam", max_iter=200, random_state=SEED,
                              early_stopping=name == "16-early",
                              validation_fraction=.20, n_iter_no_change=10)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always", ConvergenceWarning)
            model.fit(X, y)
        for warning in caught:
            if not issubclass(warning.category, ConvergenceWarning):
                warnings.warn(warning.message, warning.category)
        capped = any(issubclass(w.category, ConvergenceWarning) for w in caught)
        scores[name] = (model.score(X, y), model.score(Xval, yval),
                        f1_score(yval, model.predict(Xval), average="macro"))
        models[name] = model
        print(f"{name:>8}  {model.n_iter_:>3} iterations  "
              f"validation macro F1 {scores[name][2]:.4f}" +
              ("  (convergence warning)" if capped else ""))
    # The early-stopping run is a separate intervention on the 16-unit baseline.
    best = max(ARCHITECTURES, key=lambda k: scores[k][2])
    return best, models[best], scores


def verify_training(path):
    from sklearn.metrics import confusion_matrix

    train, validation, test = prepare(path)
    best, fitted, scores = compare(train, validation)
    for label, reference in validation_scores().items():
        if not all(isclose(a, b, abs_tol=5.01e-5) for a, b in zip(scores[label], reference)):
            raise ValueError(f"Validation mismatch for {label}. Check data order and versions.")
    if best != "64":
        raise ValueError("Selected architecture differs from the study.")
    Xtest, ytest = test
    counts = confusion_matrix(ytest, fitted.predict(Xtest), labels=[0, 1, 2, 3]).tolist()
    if counts != read_counts():
        raise ValueError("The test matrix differs from the published counts.")
    print("Validation scores and all 16 test counts match.")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, help="Optional path to the original course CSV")
    args = parser.parse_args()
    matrix = verify_training(args.data) if args.data else read_counts()
    rows, summary = metrics(matrix)
    if (summary["n"], summary["correct"]) != (300, 206) or round(summary["macro_f1"], 3) != .597:
        raise ValueError("Unexpected aggregate results")
    print(f"Test accuracy {summary['correct']}/{summary['n']} = {summary['accuracy']:.1%}")
    print(f"Macro F1 {summary['macro_f1']:.3f} | Majority-class accuracy {summary['majority']:.1%}")
    for row in rows:
        print(f"Tier {row['tier']} recall {row['correct']}/{row['cases']} = {row['recall']:.1%}")


if __name__ == "__main__":
    main()
