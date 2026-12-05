import numpy as np
import pytest
from eigenfaces import Eigenfaces
from evaluate import evaluate, split_by_person


def fake_faces(people=4, per=12, dim=500, seed=0):
    rng = np.random.default_rng(seed)
    bases = rng.uniform(60, 190, (people, dim))
    light_dir = rng.normal(0, 1, dim)
    X, names = [], []
    for p in range(people):
        for _ in range(per):
            X.append(bases[p] + rng.uniform(-40, 40) * light_dir + rng.normal(0, 10, dim))
            names.append(f"p{p}_{p}")
    return np.array(X, dtype=np.float32), names


def test_eigenfaces_are_orthonormal():
    X, names = fake_faces()
    m = Eigenfaces(0.95).fit(X, names)
    gram = m.components @ m.components.T
    assert np.allclose(gram, np.eye(len(gram)), atol=1e-3)


def test_eigenfaces_match_svd_pca():
    X, names = fake_faces()
    m = Eigenfaces(0.95).fit(X, names)
    k = len(m.components)
    _, _, Vt = np.linalg.svd(X - X.mean(0), full_matrices=False)
    overlap = np.linalg.svd(m.components @ Vt[:k].T, compute_uv=False)
    assert np.allclose(overlap, 1, atol=1e-2)


def test_recognises_known_person():
    X, names = fake_faces()
    model = Eigenfaces().fit(X[::2], np.array(names)[::2])
    hits = [model.match(X[i])[0] == names[i] for i in range(1, len(X), 2)]
    assert np.mean(hits) > 0.9


def test_save_and_load(tmp_path):
    X, names = fake_faces()
    m = Eigenfaces().fit(X, names)
    path = tmp_path / "m.npz"
    m.save(path)
    loaded = Eigenfaces.load(path)
    assert loaded.match(X[0]) == pytest.approx(m.match(X[0]))


def test_split_keeps_test_photos_separate():
    names = np.array(["a"] * 10 + ["b"] * 10)
    train, test = split_by_person(names, 5)
    assert not set(train) & set(test)
    assert len(test) == 10


def test_evaluate_returns_accuracy_and_threshold():
    X, names = fake_faces(people=4, per=12)
    result = evaluate(X, names, holdout=4, verbose=False)
    assert result["accuracy"] > 0.9
    assert result["threshold"] > 0
