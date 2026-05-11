import numpy as np
class PCA:
    def __init__(self, n_components):
        self.n_components = n_components
        self.components = None
        self.mean = None
        self.explained_variance = None
    def fit(self, X):
        #Mean Centering
        self.mean = np.mean(X, axis=0)
        X_centered = X - self.mean
        #Covariance Matrix
        cov_matrix = np.cov(X_centered, rowvar=False)
        #Eigen Decomposition
        eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)
        #Sort Eigenvalues & Eigenvectors
        sorted_idx = np.argsort(eigenvalues)[::-1]
        eigenvalues = eigenvalues[sorted_idx]
        eigenvectors = eigenvectors[:, sorted_idx]
        #Select Principal Components
        self.components = eigenvectors[:, :self.n_components]
        #Store explained variance
        self.explained_variance = eigenvalues[:self.n_components]
    def transform(self, X):
        #Center data
        X_centered = X - self.mean
        #Project data
        return np.dot(X_centered, self.components)
    def fit_transform(self, X):
        self.fit(X)
        return self.transform(X)

# Sample dataset
X = np.array([
    [2.5, 2.4],
    [0.5, 0.7],
    [2.2, 2.9],
    [1.9, 2.2],
    [3.1, 3.0],
    [2.3, 2.7],
    [2.0, 1.6],
    [1.0, 1.1],
    [1.5, 1.6],
    [1.1, 0.9]
])

# Create PCA object
pca = PCA(n_components=1)
# Transform data
X_transformed = pca.fit_transform(X)
print("Original Shape:", X.shape)
print("Transformed Shape:", X_transformed.shape)
print("\nProjected Data:\n")
print(X_transformed)
print("\nPrincipal Components:\n")
print(pca.components)
print("\nExplained Variance:\n")
print(pca.explained_variance)



