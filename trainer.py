from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import joblib

# Training data
training_data = [
    ("open youtube", "browser"),
    ("open google", "browser"),
    ("search python", "browser"),
    ("run browser", "browser"),
    ("what is", "browser"),
    ("who is", "browser"),
    ("what are", "browser"),
    ("who are", "browser"),
    ("information on earth", "browser"),
    ('open youtube', 'browser'),
    ('launch youtube', 'browser'),
    ('start youtube', 'browser'),
    ('open chrome', 'browser'),
    ('launch chrome', 'browser'),
    ('start chrome', 'browser'),
    ('open spotify', 'browser'),
    ('launch spotify', 'browser'),
    ('start spotify', 'browser'),
    ('open google', 'browser'),
    ('launch google', 'browser'),
    ('start google', 'browser'),
    
    ("add 5 and 7", "math"),
    ("multiply 9 and 3", "math"),
    ("subtract 10 from 20", "math"),
    ("sub 3 from 8", "math"),
    ("mul 10 and 3", "math"),
    ("div 6 with 10", "math"),
    ("calculate 9+6", "math"),
    ("add numbers", "math"),
    ("add values", "math"),
    ("multiply numbers", "math"),
    ("multiply values", "math"),
    ("6 + 9", "math"),
    ("4 = 4", "math"),
    ("4 / 2", "math"),
    ("4 * 6", "math"),
    ("78 x 2", "math"),
    ("sum 5 and 23", "math"),
    ("remove 3 from 9", "math"),
    ("distribute 50 in 5", "math"),

    ("create file notes.txt", "file"),
    ("create me a file notes.txt", "file"),
    ("create me a file", "file"),
    ("rename a file", "file"),
    ("delete a file", "file"),
    ("remove this file", "file"),
    ("show me my documents", "file"),
    ("delete my documents", "file"),
    ("show me my documents", "file"),
    ("read file notes.txt", "file"),

    ("hello", "chat"),
    ("i am ayaan","chat"),
    ("i like", "chat"),
    ("you are really helpful", "chat"),
    ("thank you", "chat"),
    ("good morning", "chat"),
    ("hi", "chat"),
    ("i hate", "chat"),
    ("hello", "chat"),
    ("lets chat", "chat"),
    ("lets talk", "chat"),
    ("how are you", "chat")
]

# Split data
X = [text for text, label in training_data]
y = [label for text, label in training_data]

# ML pipeline
model = Pipeline([
    ("vectorizer", CountVectorizer(lowercase=True,token_pattern=r"(?u)\b\w+\b|[+*/=-]",ngram_range=(1,2))),
    ("classifier", MultinomialNB())
])

# Train model
model.fit(X, y)

# Save model
joblib.dump(model, "intent_model.pkl")

print("Model trained successfully!")
