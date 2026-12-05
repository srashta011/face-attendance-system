import os
import numpy as np
from config import VARIANCE_KEPT, THRESHOLD_PATH
from eigenfaces import Eigenfaces


def split_by_person(names, holdout):
    train_idx, test_idx = [], []
    for person in sorted(set(names)):
        idx = [i for i, n in enumerate(names) if n == person]
        if len(idx) > holdout + 2:
            train_idx += idx[:-holdout]
            test_idx += idx[-holdout:]
        else:
            train_idx += idx
    return train_idx, test_idx


def evaluate(X, names, holdout=5, variance=VARIANCE_KEPT, verbose=True):
    names = np.array(names)
    train_idx, test_idx = split_by_person(names, holdout)
    if not test_idx:
        raise ValueError("Each person needs more photos to hold some back for testing.")

    model = Eigenfaces(variance).fit(X[train_idx], names[train_idx])
    known = [(model.match(X[i]), names[i]) for i in test_idx]
    known_dist = np.array([d for (_, d), _ in known])
    known_ok = np.array([pred == true for (pred, _), true in known])

    stranger_dist = []
    people = sorted(set(names))
    if len(people) >= 2:
        for person in people:
            keep = [i for i in train_idx if names[i] != person]
            if len(keep) < 2:
                continue
            m = Eigenfaces(variance).fit(X[keep], names[keep])
            stranger_dist += [m.match(X[i])[1] for i in test_idx if names[i] == person]
    stranger_dist = np.array(stranger_dist)

    all_d = np.concatenate([known_dist, stranger_dist]) if len(stranger_dist) else known_dist
    thresholds = np.linspace(all_d.min(), all_d.max(), 15)
    rows = []
    for t in thresholds:
        right = float(np.mean(known_ok & (known_dist < t)))
        wrong_who = float(np.mean(~known_ok & (known_dist < t)))
        stranger_in = float(np.mean(stranger_dist < t)) if len(stranger_dist) else float("nan")
        rows.append((float(t), right, wrong_who, stranger_in))

    score = [r[1] - (0 if np.isnan(r[3]) else r[3]) - r[2] for r in rows]
    best = rows[int(np.argmax(score))]

    if verbose:
        print(f"Test photos: {len(test_idx)} | stranger tests: {len(stranger_dist)}")
        print(f"Nearest-match accuracy with no threshold: {known_ok.mean():.0%}\n")
        print(f"{'threshold':>10} {'recognised':>11} {'wrong name':>11} {'stranger let in':>16}")
        for t, right, wrong, strg in rows:
            print(f"{t:>10.0f} {right:>11.0%} {wrong:>11.0%} {strg:>16.0%}")
        print(f"\nSuggested threshold: {best[0]:.0f}")
    return {"accuracy": float(known_ok.mean()), "rows": rows, "threshold": best[0]}


if __name__ == "__main__":
    from preprocess import load_dataset
    X, names = load_dataset()
    result = evaluate(X, names)
    os.makedirs("models", exist_ok=True)
    with open(THRESHOLD_PATH, "w") as f:
        f.write(f"{result['threshold']:.1f}")
    print(f"Saved threshold to {THRESHOLD_PATH}")
