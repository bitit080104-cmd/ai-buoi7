from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

X, y = load_iris(return_X_y=True)
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)

sc = StandardScaler().fit(X_tr)                 # chỉ học tham số trên tập train
mlp = MLPClassifier(hidden_layer_sizes=(16, 8), max_iter=2000,
                    random_state=0)             # 2 lớp ẩn: 16 và 8 nơ-ron
mlp.fit(sc.transform(X_tr), y_tr)
print("MLP accuracy:", round(mlp.score(sc.transform(X_te), y_te), 3))

# --- So sánh mô hình bằng kiểm tra chéo 5 phần ---
knn = KNeighborsClassifier(5)
models = {"Cây quyết định": DecisionTreeClassifier(max_depth=3, random_state=0),
          "k-NN": knn, "MLP": mlp}
for name, m in models.items():
    s = cross_val_score(m, sc.transform(X), y, cv=5)
    print(f"{name:15s} {s.mean():.3f} ± {s.std():.3f}")

# --- Đánh giá trên dữ liệu chưa dùng để huấn luyện ---
pred = mlp.predict(sc.transform(X_te))
print("Accuracy:", round(accuracy_score(y_te, pred), 3))
print(confusion_matrix(y_te, pred))
print(classification_report(y_te, pred, target_names=load_iris().target_names))
