from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Training examples for chatbot intents
training_data = {
    "greeting": [
        "hello", "hi", "hey", "good morning",
        "hello assistant", "how are you"
    ],
    "blood_groups": [
        "what are blood groups", "list blood types",
        "tell me about blood groups", "what is O positive",
        "which blood groups exist"
    ],
    "eligibility": [
        "who can donate blood", "am I eligible",
        "blood donation requirements", "minimum age for donation",
        "who is eligible to donate"
    ],
    "preparation": [
        "how to prepare for donation",
        "what should I do before donating",
        "can I eat before blood donation",
        "tips before donating blood"
    ],
    "benefits": [
        "benefits of donating blood",
        "why should I donate blood",
        "importance of blood donation",
        "how does blood donation help"
    ],
    "thanks": [
        "thank you", "thanks", "that helped"
    ],
    "emergency": [
        "need blood urgently", "this is an emergency",
        "someone needs blood immediately"
    ]
}

responses = {
    "greeting":
        "Hello! Welcome to Smart Blood Donation Assistant. How can I help you?",

    "blood_groups":
        "The eight commonly listed ABO/Rh blood types are A+, A-, B+, B-, AB+, AB-, O+ and O-. Consult a blood bank for compatibility testing.",

    "eligibility":
        "Donation eligibility depends on age, health, hemoglobin, weight and local guidelines. Please consult an authorized blood donation centre.",

    "preparation":
        "Eat a healthy meal, stay hydrated and follow the instructions of your authorized blood donation centre.",

    "benefits":
        "Blood donation helps maintain supplies for patients who need transfusions during medical treatment, surgery or emergencies.",

    "thanks":
        "You're welcome! Thank you for supporting blood donation.",

    "emergency":
        "For urgent blood requirements, contact an authorized blood bank or hospital directly. This prototype cannot coordinate emergency transfusions."
}

# Prepare training data
sentences = []
labels = []

for intent, examples in training_data.items():
    for example in examples:
        sentences.append(example)
        labels.append(intent)

# Build machine learning pipeline
model = Pipeline([
    ("vectorizer", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train the classifier
model.fit(sentences, labels)


def get_response(message):
    if not message or not message.strip():
        return "Please enter a question."

    prediction = model.predict([message])[0]
    confidence = max(model.predict_proba([message])[0])

    if confidence < 0.28:
        return (
            "Sorry, I couldn't understand that. "
            "Ask me about blood groups, eligibility, "
            "preparation or donation benefits."
        )

    return responses[prediction]