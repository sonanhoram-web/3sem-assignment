
import numpy as np
from sklearn.naive_bayes import GaussianNB, MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# ---------- Part A: Gaussian Naive Bayes ----------
# Features: [attendance %, study hours per day]   Label: 1 = Pass, 0 = Fail
print("\n--------------------------------")
print("Student Name: Sonanzat Horam")
print("This is my 4th practical program")

X = np.array([
    [95, 5], [90, 4], [85, 4], [80, 3.5], [92, 6], [88, 5], [75, 3], [70, 3],
    [60, 2], [55, 1.5], [50, 1], [45, 1], [65, 2], [40, 0.5], [58, 1], [72, 2.5],
    [82, 4], [48, 1.5], [91, 5.5], [62, 1.8]
])
y = np.array([1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=1, stratify=y)
gnb = GaussianNB()
gnb.fit(X_train, y_train)
print("=== Gaussian Naive Bayes (Student Pass/Fail) ===")
print("Test accuracy:", accuracy_score(y_test, gnb.predict(X_test)))

new_student = [[78, 3]]   # 78% attendance, 3 hours study
pred = gnb.predict(new_student)[0]
prob = gnb.predict_proba(new_student)[0]
print("New student (attendance=78, hours=3) ->", "PASS" if pred == 1 else "FAIL")
print(f"P(Fail)={prob[0]:.3f}, P(Pass)={prob[1]:.3f}")

# ---------- Part B: Multinomial Naive Bayes ----------
messages = [
    "Win a free prize now", "Congratulations you won lottery claim now",
    "Free entry in cash prize contest", "Urgent offer limited time buy now",
    "Get cheap loans instantly click here", "You have won a free gift card",
    "Exclusive deal free recharge today", "Claim your reward now",
    "Hi are we meeting for lunch", "Please send the assignment notes",
    "Class starts at ten tomorrow", "Call me when you reach home",
    "Project submission is on Monday", "Happy birthday have a great day",
    "Can you share the lecture slides", "Let us study together in the evening",
]
labels = [1] * 8 + [0] * 8    # 1 = Spam, 0 = Not Spam

vec = CountVectorizer()
X_text = vec.fit_transform(messages)       # word count matrix
mnb = MultinomialNB()
mnb.fit(X_text, labels)

print("\n=== Multinomial Naive Bayes (Spam Classifier) ===")
tests = ["Free cash prize, claim now", "Are you coming to class tomorrow", "Win a free gift today"]
preds = mnb.predict(vec.transform(tests))
for t, p in zip(tests, preds):
    print(f"'{t}' -> {'Spam' if p == 1 else 'Not Spam'}")