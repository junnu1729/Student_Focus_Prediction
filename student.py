import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

data = pd.read_csv('data.csv')

encoder = LabelEncoder()
data['focus'] = encoder.fit_transform(data['focus'])

X = data[['study_hours', 'mobile_hours', 'sleep_hours', 'attendance']]
y = data['focus']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = DecisionTreeClassifier(
    max_depth=6,
    min_samples_split=20,
    random_state=42
)

model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, pred))

new_student = pd.DataFrame(
    [[5, 3, 7, 80]],
    columns=['study_hours', 'mobile_hours', 'sleep_hours', 'attendance']
)

result = model.predict(new_student)
focus_level = encoder.inverse_transform(result)[0]

print("Predicted focus level for the new student:", encoder.inverse_transform(result)[0])

def give_suggestions(study_hours, mobile_hours, sleep_hours, attendance, focus_level):
    suggestions = []
    
    if focus_level == 'low':
        if study_hours < 4:
            suggestions.append("Increase study hours to at least 4 hours per day.")
        if mobile_hours > 2:
            suggestions.append("Reduce mobile phone usage to less than 2 hours per day.")
        if sleep_hours < 7:
            suggestions.append("Ensure at least 7 hours of sleep each night.")
        if attendance < 75:
            suggestions.append("Improve attendance to at least 75%.")
    elif focus_level == 'medium':
        if study_hours < 6:
            suggestions.append("Try to study for at least 6 hours per day.")
        if mobile_hours > 1:
            suggestions.append("Limit mobile phone usage to 1 hour per day.")
        if sleep_hours < 8:
            suggestions.append("Aim for 8 hours of sleep each night.")
        if attendance < 85:
            suggestions.append("Increase attendance to at least 85%.")
    else:  # high focus
        suggestions.append("Maintain your current habits to keep a high focus level.")
    
    return suggestions


suggestions = give_suggestions(5, 3, 7, 80, focus_level)

print("Suggestions to improve focus:")
for s in suggestions:
    print("-", s)

plt.figure(figsize=(16,10))
plot_tree(
    model,
    feature_names=['study_hours', 'mobile_hours', 'sleep_hours', 'attendance'],
    class_names=encoder.classes_,
    filled=True,
    rounded=True
)

plt.title("Student Focus Prediction Decision Tree")
plt.show()

