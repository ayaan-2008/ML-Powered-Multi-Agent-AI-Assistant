# ML-Powered Multi-Agent AI Assistant

An intelligent AI assistant built using **Machine Learning**, **NLP**, and a **Multi-Agent Architecture** capable of understanding user commands and dynamically routing them to specialized agents.

[![machine-learning](https://img.shields.io/badge/machine--learning-ML-blue)](https://github.com/topics/machine-learning)
[![nlp](https://img.shields.io/badge/nlp-NLP-orange)](https://github.com/topics/nlp)
[![artificial-intelligence](https://img.shields.io/badge/artificial--intelligence-AI-green)](https://github.com/topics/artificial-intelligence)
[![python](https://img.shields.io/badge/python-3776AB?style=flat&logo=python&logoColor=white)](https://github.com/topics/python)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F8993D?style=flat&logo=scikit-learn&logoColor=white)](https://github.com/topics/scikit-learn)
[![intent-classification](https://img.shields.io/badge/intent--classification-Task-red)](https://github.com/topics/intent-classification)
[![multi-agent](https://img.shields.io/badge/multi--agent-Architecture-purple)](https://github.com/topics/multi-agent)
[![chatbot](https://img.shields.io/badge/chatbot-Chatbot-yellow)](https://github.com/topics/chatbot)
[![text-classification](https://img.shields.io/badge/text--classification-NLP-blueviolet)](https://github.com/topics/text-classification)
[![ai-assistant](https://img.shields.io/badge/ai--assistant-Assistant-critical)](https://github.com/topics/ai-assistant)

---

# 📌 Overview

<img width="1379" height="969" alt="image" src="https://github.com/user-attachments/assets/22a15a92-09c3-427b-93e9-3826f3cfde23" />


This project combines:
- Machine Learning
- NLP-based intent recognition
- Agent routing systems
- Modular AI architecture

to create a lightweight intelligent assistant capable of classifying and responding to different categories of user commands.

The assistant predicts user intent using a trained ML model and activates the appropriate agent dynamically.

---

# 🧠 Core Features

✅ NLP-Based Intent Classification  
✅ Machine Learning Command Recognition  
✅ Multi-Agent Routing System  
✅ Mathematical Expression Recognition  
✅ Browser Command Interpretation  
✅ Conversational Chat Support  
✅ File Operation Detection  
✅ Modular & Scalable Architecture  

---

# 🏗️ System Architecture

```text
USER INPUT
     ↓
Intent Classification Model
     ↓
Intent Prediction
     ↓
Agent Routing System
     ↓
┌──────────────┬─────────────┬────────────┬────────────┐
│ Browser Agent│ Math Agent │ File Agent │ Chat Agent │
└──────────────┴─────────────┴────────────┴────────────┘


| Technology      | Purpose                |
| --------------- | ---------------------- |
| Python          | Core Programming       |
| Scikit-learn    | Machine Learning       |
| CountVectorizer | NLP Text Vectorization |
| MultinomialNB   | Intent Classification  |
| Joblib          | Model Serialization    |
| NLP             | Command Understanding  |
📂 Project Structure
ML-Powered-Multi-Agent-AI-Assistant/
│
├── trainer.py
├── agent.py
├── intent_model.pkl
└── README.md

🧪 Machine Learning Workflow
1️⃣ Training Data Collection

The model is trained using manually labeled command-intent datasets.

Example:

("open youtube", "browser")
("6 + 9", "math")
("create file notes.txt", "file")
("hello", "chat")
2️⃣ Text Vectorization

The project uses:

CountVectorizer()

to convert textual commands into numerical vectors understandable by the ML model.

Configuration Used:

CountVectorizer(
    lowercase=True,
    token_pattern=r"(?u)\b\w+\b|[+*/=-]",
    ngram_range=(1,2)
)
Features:
Lowercase normalization
Mathematical operator recognition
Bigram support
3️⃣ Intent Classification

The assistant uses:

MultinomialNB()

to classify commands into predefined intents.

Supported Intents:

browser
math
file
chat
4️⃣ Model Training
model.fit(X, y)

The model learns relationships between:

command patterns
intent labels
5️⃣ Model Serialization
joblib.dump(model, "intent_model.pkl")

The trained model is saved locally for fast reuse.

🚀 Installation
Clone Repository
git clone https://github.com/ayaan-2008/ML-Powered-Multi-Agent-AI-Assistant.git
Install Dependencies
pip install -r requirements.txt
▶️ Running The Project
Step 1 — Train The Model
python trainer.py

This generates:

intent_model.pkl
Step 2 — Run The Assistant
python agent.py
💬 Example Interaction
Enter Command: open youtube

Detected Intent: browser

Browser Agent Activated
📖 Supported Command Types
🌐 Browser Commands
open youtube
launch chrome
search python
information on earth

➗ Math Commands
6 + 9
multiply 9 and 3
calculate 9+6
78 x 2

📁 File Commands
create file notes.txt
read file notes.txt

💬 Chat Commands
hello
how are you
lets talk
thank you
🧩 Current Capabilities
NLP Intent Recognition
Command Classification
Multi-Agent Routing
Lightweight ML Pipeline
Mathematical Input Recognition
Conversational AI Handling
Modular AI Framework
🔮 Future Improvements
🎙️ Voice Recognition
🔊 Text-To-Speech
🧠 Context Memory
⚡ Dynamic Agent Execution
🤖 Neural Network Integration
🧭 Agentic AI Planning System
🌐 API Integration
🗄️ Database Memory System
📚 Technical Concepts Demonstrated

This project demonstrates:

Natural Language Processing
Text Vectorization
Intent Classification
Machine Learning Pipelines
Agent Routing Systems
Modular AI Architecture
NLP Tokenization
Model Persistence
🎯 Project Classification

ML-Powered Multi-Agent AI Assistant

This project represents an early-stage intelligent agent architecture capable of:

dynamic intent recognition
modular task routing
scalable AI system expansion
📌 Conclusion

The ML-Powered Multi-Agent AI Assistant demonstrates how Machine Learning and NLP can be integrated into modular AI systems to create intelligent command interpretation architectures.

This project serves as a foundational step toward:

Autonomous AI Assistants
Agentic AI Systems
Intelligent Automation Platforms
NLP-Based Command Systems
👨‍💻 Author

Developed by Abdul Ayaan
