import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree

# Features: [engine_size, horsepower]
# For normal cars as well (no turbo)
X = [
    [2.5, 182], #subaru outback
    [2.5, 203], # rav4
    [2.5, 181], # outlanders
    [1.5, 175],
    [2.0, 255], # x3
    [3.6, 375],
    [3.0, 280]

]

# Labels (Categories)
# 0 = small car, 1 = Medium car, 2 = large car
y = [1, 1, 1, 0, 0, 2, 2]

model = DecisionTreeClassifier()

model.fit(X, y)

new_car = [[1.5, 300]]

prediction = model.predict(new_car)

print(prediction[0])

plt.figure(figsize=(12, 8))

plot_tree(
    model,
    feature_names=["engine_size", "horse_power"],
    class_names=["Small", "Medium", "Large"],
    filled=True
)

plt.show()