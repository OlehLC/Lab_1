import numpy as np
import matplotlib.pyplot as plt
from minisom import MiniSom
from sklearn import datasets
from sklearn.preprocessing import normalize
from sklearn.metrics import silhouette_score


def test_som(X, y, map_size=(10,10), epochs=100, title="Dataset"):
    # Data preprocessing
    X_norm = normalize(X, norm='l2')

    # Model creating
    som = MiniSom(
        x=map_size[0],
        y=map_size[1],
        input_len=X.shape[1],
        sigma=1,
        learning_rate=0.5,
        random_seed=42
    )
    som.random_weights_init(X_norm)
    som.train_random(X_norm, epochs*len(y))

    # Visualizing
    plt.figure(figsize=(6,6))
    plt.title(f"U-Matrix ({title})")
    u_matrix = som.distance_map()
    plt.imshow(u_matrix, cmap='gray')
    plt.colorbar()

    plt.show()

    # Evaluation
    winners = np.array([som.winner(x) for x in X_norm])
    labels = winners[:,0] * map_size[1] + winners[:,1]

    sil_score = silhouette_score(X_norm, labels)
    qe = np.mean([np.linalg.norm(x - som.get_weights()[w]) for x, w in zip(X_norm, winners)])

    print(f"=== {title} ===")
    print("Silhouette score:", round(sil_score, 4))
    print("Quantization error:", round(qe, 4))


# =============================== Three datasets test ===============================
iris = datasets.load_iris()
test_som(iris.data, iris.target, map_size=(10, 10), epochs=50, title="Iris")

wine = datasets.load_wine()
test_som(wine.data, wine.target, map_size=(10, 10), epochs=50, title="Wine")

cancers = datasets.load_breast_cancer()
test_som(cancers.data, cancers.target, map_size=(15, 15), epochs=100, title="Breast cancer")