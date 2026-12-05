import numpy as np


class Eigenfaces:
    def __init__(self, variance_kept=0.95):
        self.variance_kept = variance_kept
        self.mean = None
        self.components = None
        self.weights = None
        self.names = None
        self.explained = None

    def fit(self, X, names):
        X = np.asarray(X, dtype=np.float32)
        if len(X) < 2:
            raise ValueError("Need at least 2 training images.")

        self.mean = X.mean(axis=0)
        A = X - self.mean

        small = A @ A.T
        vals, vecs = np.linalg.eigh(small)
        order = np.argsort(vals)[::-1]
        vals = np.clip(vals[order], 0, None)
        vecs = vecs[:, order]

        ratio = np.cumsum(vals) / vals.sum()
        k = int(np.searchsorted(ratio, self.variance_kept) + 1)
        k = max(1, min(k, len(X) - 1))
        self.explained = float(ratio[k - 1])

        comps = A.T @ vecs[:, :k]
        comps /= np.linalg.norm(comps, axis=0) + 1e-8
        self.components = comps.T.astype(np.float32)

        self.weights = A @ self.components.T
        self.names = np.array(names)
        return self

    def project(self, x):
        return (np.asarray(x, dtype=np.float32) - self.mean) @ self.components.T

    def match(self, x):
        recipe = self.project(x)
        dists = np.linalg.norm(self.weights - recipe, axis=1)
        i = int(np.argmin(dists))
        return str(self.names[i]), float(dists[i])

    def save(self, path):
        np.savez(path, mean=self.mean, components=self.components,
                 weights=self.weights, names=self.names,
                 variance_kept=self.variance_kept, explained=self.explained)

    @classmethod
    def load(cls, path):
        d = np.load(path)
        model = cls(float(d["variance_kept"]))
        model.mean, model.components = d["mean"], d["components"]
        model.weights, model.names = d["weights"], d["names"]
        model.explained = float(d["explained"])
        return model
