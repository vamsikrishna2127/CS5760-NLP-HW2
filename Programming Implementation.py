import numpy as np


cm = np.array([
    [5, 10, 5],
    [15, 20, 10],
    [0, 15, 10]
])

classes = ["Cat", "Dog", "Rabbit"]

total = np.sum(cm)
tp = np.diag(cm)

precision = []
recall = []

for i in range(len(classes)):
    predicted = np.sum(cm[i, :])
    actual = np.sum(cm[:, i])
    
    p = tp[i] / predicted
    r = tp[i] / actual
    
    precision.append(p)
    recall.append(r)
    
    print(f"{classes[i]} Precision: {p:.2f}")
    print(f"{classes[i]} Recall: {r:.2f}\n")

macro_precision = np.mean(precision)
macro_recall = np.mean(recall)

micro_precision = np.sum(tp) / total
micro_recall = micro_precision

print("Macro Precision:", round(macro_precision, 2))
print("Macro Recall:", round(macro_recall, 2))
print("Micro Precision:", round(micro_precision, 2))
print("Micro Recall:", round(micro_recall, 2))