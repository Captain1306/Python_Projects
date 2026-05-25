import pandas as pd
import numpy as np

class NaiveBayes():

    def __init__(self, X, y):
        self.num_examples, self.num_features = X.shape
        self.num_classes = len(np.unique(y))
        self.eps = 1e-6

    def fit(self, X, y):
        self.classes_mean = {}
        self.classes_variance = {}
        self.classes_prior = {}

        for c in range(self.num_classes):
            X_c = X[y == c]
            self.classes_mean[str(c)] = np.mean(X_c, axis=0)
            self.classes_variance[str(c)] = np.var(X_c, axis=0)
            self.classes_prior[str(c)] = X_c.shape[0] / self.num_examples

    def predict(self, X):
        probs = np.zeros((X.shape[0], self.num_classes))
        for c in range(self.num_classes):
            prior = self.classes_prior[str(c)]
            probs_c = self.density_function(
                X,
                self.classes_mean[str(c)],
                self.classes_variance[str(c)]
            )
            probs[:, c] = probs_c + np.log(prior)
        return np.argmax(probs, axis=1)
    
    def density_function(self, X, mean, sigma):
        const = (
            -self.num_features / 2 * np.log(2 * np.pi)
            - 0.5 * np.sum(np.log(sigma + self.eps))
        )
        probs = 0.5 * np.sum(
            np.square(X - mean) / (sigma + self.eps),
            axis=1
        )
        return const - probs
    
if __name__ == '__main__':

    x = np.load(r"D:\Programming\datasets\x.npy")
    y = np.load(r"D:\Programming\datasets\y.npy")

    print(x.shape)
    print(y.shape)

    NB = NaiveBayes(x, y)

    NB.fit(x, y)

    y_pred = NB.predict(x)

    accuracy = np.sum(y_pred == y) / x.shape[0]

    print("Accuracy:", accuracy)
