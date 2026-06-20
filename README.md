# 🩺 Medical Chatbot with LLMs, LangChain, Pinecone, Flask, and AWS

An AI-powered medical chatbot web application built with Python and Flask. The project is designed to provide general, educational, and context-aware healthcare information through a chatbot interface.

The application currently includes a working Flask backend, a responsive chatbot user interface, a chat API endpoint, safety disclaimers, Git version control, and GitHub repository integration.

The next phase of the project will add Retrieval-Augmented Generation (RAG) using LangChain, Pinecone vector search, medical knowledge documents, and a Large Language Model.

Built by Karishma Shaik

> **Medical Disclaimer:** This chatbot is for educational and informational purposes only. It does not provide medical diagnosis, treatment recommendations, prescriptions, or emergency medical advice. For emergencies, call 911 or contact your local emergency services.

---

## 📌 Project Overview

The Medical Chatbot is a web-based healthcare information assistant that allows users to type general health and wellness questions through a clean chatbot interface.

The project is being built as a professional Generative AI and full-stack application. It combines backend API development, user interface development, environment management, GitHub version control, and planned AI retrieval architecture.

The final version will use a Retrieval-Augmented Generation pipeline. Instead of allowing the AI model to answer only from general model knowledge, the chatbot will search trusted medical content stored in a vector database and use that retrieved context to generate a more relevant response.

This project demonstrates practical skills in:

* Python development
* Flask backend APIs
* HTML, CSS, and JavaScript frontend development
* Chatbot UI design
* REST API integration
* Environment variable management
* Git and GitHub workflow
* LangChain orchestration
* Pinecone vector databases
* Retrieval-Augmented Generation
* Large Language Model integration
* AWS cloud deployment planning

---

# ✅ Current Project Status

## Completed Features

The following features are currently implemented and working locally:

* Flask backend application
* Homepage route using Flask templates
* Responsive chatbot user interface
* User text input field
* Send button interaction
* JavaScript frontend chat behavior
* Flask `POST /chat` API route
* Temporary chatbot response API
* Medical safety disclaimer
* Virtual environment setup
* Python dependency management using `requirements.txt`
* `.env` support for future API keys
* `.gitignore` configuration
* Git initialization
* First Git commit
* GitHub repository setup
* Initial project push to GitHub

## Planned Features

The following features will be added during the next phases:

* LangChain integration
* Medical PDF or text document ingestion
* Text chunking and preprocessing
* Embedding generation
* Pinecone vector database integration
* Medical knowledge retrieval
* LLM response generation
* RAG chatbot pipeline
* Better chatbot responses
* API key integration using `.env`
* Loading message while chatbot responds
* Error handling for unavailable AI services
* Chat history
* AWS deployment
* Docker support
* Automated testing

---

# 🚀 Key Features

## 1. 💬 Interactive Medical Chatbot Interface

The project includes a clean and responsive chatbot interface where users can type general health-related questions.

The interface includes:

* Medical Chatbot heading
* AI Health Assistant label
* User input field
* Send button
* Chat message area
* User message display
* Bot response display
* Medical disclaimer
* Emergency notice

Example user question:

```text
What are common symptoms of diabetes?
```

Current chatbot behavior:

```text
The chatbot receives the question through the Flask API and returns a temporary educational response.
```

In the upcoming RAG phase, the chatbot will retrieve relevant medical knowledge before generating the answer.

---

## 2. 🧠 Flask Backend API

The backend is built using Flask.

Flask handles:

* Serving the chatbot webpage
* Rendering the HTML template
* Receiving user questions
* Processing JSON request data
* Returning JSON chatbot responses
* Supporting future LangChain and Pinecone integration

Current backend route:

```text
GET /
```

This route loads the chatbot interface.

Current chat API route:

```text
POST /chat
```

This route receives a user message and returns a chatbot response.

---

## 3. 📩 Chat API Request and Response

The frontend sends the user question to the Flask backend using JavaScript `fetch()`.

Example request body:

```json
{
  "message": "What are common symptoms of diabetes?"
}
```

Example current response:

```json
{
  "answer": "Thank you for your question. This is a temporary response while we connect the medical knowledge database and AI model."
}
```

Later, this response will be replaced by an LLM-generated answer grounded in retrieved medical knowledge.

---

## 4. ⚠️ Medical Safety Disclaimer

The chatbot includes a clear disclaimer to prevent users from treating it as a replacement for professional medical care.

The application informs users that it:

* Provides educational information only
* Does not diagnose medical conditions
* Does not prescribe medication
* Does not replace doctors or medical professionals
* Should not be used for emergencies

Emergency message shown in the chatbot:

```text
For emergencies, call 911 or contact local emergency services.
```

---

## 5. 🔐 Environment Variable Support

The project includes a `.env` file for future secure storage of API keys and configuration values.

Examples of future environment variables:

```text
OPENAI_API_KEY=your_openai_api_key
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_INDEX_NAME=medical-chatbot-index
```

The `.env` file is ignored by Git so API keys are not uploaded to GitHub.

---

## 6. 🧩 Git and GitHub Integration

The project is connected to GitHub and uses Git version control.

Git is used to:

* Track project changes
* Save progress using commits
* Maintain version history
* Push files to GitHub
* Keep the repository professional and organized

Initial commit message:

```text
Initial Flask medical chatbot interface
```

GitHub repository:

```text
https://github.com/krishshaik7-24/medical-chatbot-llm-langchain-pinecone-flask-aws
```

---

# 🧰 Tech Stack

## Frontend

* HTML5
* CSS3
* JavaScript
* Fetch API

## Backend

* Python 3.11
* Flask
* Jinja2
* Werkzeug

## Environment and Configuration

* python-dotenv
* `.env`
* `.gitignore`
* Python virtual environment

## Version Control

* Git
* GitHub

## Planned Generative AI Stack

* LangChain
* Pinecone
* OpenAI API or compatible LLM
* Embedding models
* Retrieval-Augmented Generation
* AWS deployment services

---

# 🏗️ Current Project Architecture

```text
medical-chatbot-llm-langchain-pinecone-flask-aws/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── src/
│   ├── helper.py
│   └── prompt.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── data/
├── research/
├── screenshots/
└── venv/
```

---

# 📂 Folder and File Explanation

## `app.py`

This is the main Flask backend application.

It currently:

* Creates the Flask app
* Loads the chatbot HTML page
* Handles the `/chat` API route
* Receives user messages
* Returns chatbot responses

Future responsibility:

* Connect LangChain
* Call Pinecone
* Retrieve medical knowledge
* Generate LLM answers

---

## `templates/index.html`

This file contains the chatbot webpage structure.

It includes:

* Page heading
* Chat conversation section
* User input field
* Send button
* Disclaimer text
* CSS file connection
* JavaScript file connection

---

## `static/style.css`

This file controls the chatbot design.

It includes:

* Background styling
* Chat card design
* User message styling
* Bot message styling
* Responsive layout
* Input styling
* Button styling
* Mobile screen support

---

## `static/script.js`

This file controls frontend chatbot behavior.

It currently:

* Reads user input
* Adds user messages to the chat window
* Sends requests to Flask
* Receives Flask API responses
* Displays bot messages
* Handles frontend errors

---

## `src/helper.py`

This file is reserved for reusable AI helper functions.

Future use:

* Load medical documents
* Split documents into chunks
* Create embeddings
* Connect Pinecone
* Create vector store utilities

---

## `src/prompt.py`

This file is reserved for chatbot prompt templates.

Future use:

* Medical chatbot system prompt
* Context-based response prompt
* Safety instructions
* Emergency response behavior
* User question formatting

---

## `data/`

This folder will store medical knowledge sources.

Future examples:

```text
medical_knowledge.pdf
medical_faqs.txt
healthcare_guidelines.csv
symptom_information.pdf
```

Only trusted, educational medical documents should be used.

---

## `research/`

This folder is for experiments and notebooks.

Future examples:

```text
pinecone_testing.ipynb
embedding_experiments.ipynb
rag_pipeline_testing.ipynb
```

---

## `screenshots/`

This folder will store screenshots for the README and LinkedIn showcase.

Recommended screenshots:

```text
chatbot-homepage.png
chatbot-question-response.png
pinecone-integration.png
aws-deployment.png
```

---

# ⚙️ How the Current Application Works

## Step 1: User Opens the Chatbot

The user opens the local Flask application in the browser.

Current local URL:

```text
http://127.0.0.1:5000/
```

---

## Step 2: Flask Loads the Homepage

Flask receives the browser request through:

```text
GET /
```

The backend loads the chatbot template:

```text
templates/index.html
```

---

## Step 3: User Types a Health Question

The user enters a general health question in the chatbot input box.

Example:

```text
What are common symptoms of diabetes?
```

---

## Step 4: JavaScript Sends the Message

The JavaScript file sends the user message to the Flask backend using a `POST` request.

Current API route:

```text
POST /chat
```

---

## Step 5: Flask Processes the Request

The Flask backend reads the JSON message from the frontend.

Current temporary chatbot behavior:

```text
The backend returns a safe educational placeholder response.
```

---

## Step 6: Chatbot Displays the Answer

The frontend receives the response and shows it inside the chatbot conversation area.

User messages appear on the right.

Bot messages appear on the left.

---

# 🧠 Planned RAG Architecture

The final chatbot will use Retrieval-Augmented Generation.

```text
User asks a medical question
        ↓
Flask receives the request
        ↓
LangChain processes the question
        ↓
Question is converted into an embedding
        ↓
Pinecone searches medical knowledge vectors
        ↓
Relevant medical document chunks are retrieved
        ↓
Retrieved context is passed to the LLM
        ↓
LLM generates a context-aware educational answer
        ↓
Flask returns the answer to the chatbot interface
```

---

# 🔍 Why Retrieval-Augmented Generation Is Useful

A normal chatbot can provide broad answers based only on its general training.

A RAG chatbot improves the answer process by retrieving relevant medical information before generating the answer.

Benefits of RAG:

* More context-aware responses
* Better grounding in available medical documents
* More relevant answers
* Easier document updates
* Better control over chatbot knowledge
* Stronger project architecture for interviews

---

# 🌐 Local Application Links

## Main Chatbot Website

Open this in your browser after starting Flask:

```text
http://127.0.0.1:5000/
```

## Chat API Endpoint

Current API endpoint:

```text
http://127.0.0.1:5000/chat
```

> Note: `/chat` is a `POST` endpoint. Opening it directly in a browser may show a method error because the browser sends a `GET` request. Use the chatbot interface, Postman, Thunder Client, or PowerShell to test it correctly.

## GitHub Repository

```text
https://github.com/krishshaik7-24/medical-chatbot-llm-langchain-pinecone-flask-aws
```

---

# 🧪 How to Test the Application

## 1. Start the Virtual Environment

Open the VS Code terminal inside the project folder and run:

```powershell
.\venv\Scripts\activate
```

Expected output:

```text
(venv) PS C:\Users\shaik\OneDrive\Desktop\Projects\medical-chatbot-llm-langchain-pinecone-flask-aws>
```

---

## 2. Start the Flask Application

Run:

```powershell
python app.py
```

Expected output:

```text
Running on http://127.0.0.1:5000
```

---

## 3. Open the Website

Open this browser link:

```text
http://127.0.0.1:5000/
```

---

## 4. Test Chatbot Messages

Try entering:

```text
What are common symptoms of diabetes?
```

```text
What are some healthy habits for better sleep?
```

```text
What should I do if I feel dehydrated?
```

Expected behavior:

* Your message appears on the right side
* The chatbot response appears on the left side
* The Flask terminal shows a `POST /chat` request
* The page does not crash

---

## 5. Test Empty Input

Click Send without typing a message.

Expected behavior:

```text
The form should not submit an empty message.
```

---

## 6. Test API Using PowerShell

Open a second terminal and run:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/chat" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"message":"What are common symptoms of diabetes?"}'
```

Expected response:

```json
{
  "answer": "Thank you for your question. This is a temporary response while we connect the medical knowledge database and AI model."
}
```

---

# 🛠️ How to Run the Project Locally

## Prerequisites

Install these tools first:

* Python 3.11
* Git
* GitHub account
* Visual Studio Code

---

## 1. Clone the Repository

```powershell
git clone https://github.com/krishshaik7-24/medical-chatbot-llm-langchain-pinecone-flask-aws.git
```

---

## 2. Move Into the Project Folder

```powershell
cd medical-chatbot-llm-langchain-pinecone-flask-aws
```

---

## 3. Create a Virtual Environment

```powershell
py -3.11 -m venv venv
```

---

## 4. Activate the Virtual Environment

```powershell
.\venv\Scripts\activate
```

---

## 5. Install Dependencies

```powershell
pip install -r requirements.txt
```

---

## 6. Run the Flask App

```powershell
python app.py
```

---

## 7. Open in Browser

```text
http://127.0.0.1:5000/
```

---

# ⚠️ Error Handling

The current application handles basic user input validation.

Current behavior includes:

* Empty user messages are rejected
* A friendly response is returned if no question is entered
* Frontend catches chatbot API errors
* A fallback message is displayed if the request fails
* Flask debug mode helps identify development errors

Future error handling will include:

* Invalid API key errors
* Pinecone connection errors
* Missing medical document errors
* LLM response errors
* Timeout errors
* Rate limit errors
* Unsafe or emergency medical questions
* Vector database retrieval failures

---

# 🔐 Security Notes

The project uses `.gitignore` to prevent sensitive files from being uploaded to GitHub.

Ignored files include:

```text
venv/
.env
__pycache__/
*.pyc
.vscode/
```

Important rule:

```text
Never upload API keys, passwords, tokens, or `.env` files to GitHub.
```

---

# 🧠 Challenges Solved So Far

## Flask Environment Setup

The project required a modern Python version for compatibility with Flask and future AI libraries.

Solution:

```text
Python 3.11 virtual environment was created and activated for the project.
```

---

## Clean Project Structure

A professional project needs separate folders for backend logic, frontend files, future data, screenshots, and research work.

Solution:

```text
Created a clean folder structure using src, templates, static, data, research, and screenshots folders.
```

---

## Frontend and Backend Connection

The chatbot UI needed to communicate with the Flask backend.

Solution:

```text
JavaScript fetch() sends the user question to the Flask POST /chat route and displays the response dynamically.
```

---

## GitHub Repository Setup

The local project needed to be connected to a public GitHub repository.

Solution:

```text
Initialized Git, created a main branch, added a remote origin, committed project files, and pushed the project to GitHub.
```

---

# 💡 Why This Project Is Useful

This project provides a foundation for a medical information assistant that can help users access general educational healthcare information in a conversational format.

It can be useful for:

* General health education
* Wellness awareness
* Symptom information guidance
* Medical FAQ support
* Healthcare information retrieval
* Learning about RAG systems
* Demonstrating Generative AI project skills

The project is also valuable as a portfolio project because it demonstrates both AI architecture and full-stack implementation.

---

# 🔮 Future Improvements

Possible future enhancements include:

* Add OpenAI, Claude, Gemini, or AWS Bedrock model integration
* Add LangChain retrieval chain
* Add Pinecone vector search
* Add trusted medical PDF knowledge base
* Add document upload feature
* Add chat history
* Add user authentication
* Add database support for previous conversations
* Add loading animation
* Add citation sources for retrieved answers
* Add multilingual support
* Add voice input
* Add voice output
* Add doctor appointment resources
* Add AWS EC2 deployment
* Add AWS S3 document storage
* Add Docker containerization
* Add unit tests
* Add CI/CD pipeline
* Add monitoring and logging
* Add rate limiting
* Add user feedback buttons

---

# 🎯 Interview Talking Points

This project demonstrates my ability to build a full-stack AI chatbot application using Python and Flask.

I created a responsive chatbot interface using HTML, CSS, and JavaScript. The frontend captures user questions and sends them to a Flask backend through a REST API endpoint.

The Flask backend processes the request and returns a structured chatbot response. I also added safety disclaimers because the project handles healthcare-related information and should not be treated as medical diagnosis or emergency support.

The project uses a clean and scalable architecture with separate folders for backend helper functions, chatbot prompts, frontend templates, static assets, future medical documents, and research experiments.

I set up a Python 3.11 virtual environment, managed dependencies with `requirements.txt`, protected sensitive values using `.env` and `.gitignore`, and pushed the complete initial application to GitHub using Git.

The next phase is implementing a Retrieval-Augmented Generation architecture using LangChain, Pinecone, and an LLM. The chatbot will retrieve relevant medical knowledge from a vector database before generating answers, which will make responses more context-aware and grounded in available documents.

---

# 👩‍💻 Author

Karishma Shaik

AI / Generative AI Developer

---

# 🔗 GitHub Repository

```text
https://github.com/krishshaik7-24/medical-chatbot-llm-langchain-pinecone-flask-aws
```

---

# ✅ Final Project Status

## Phase 1: Flask Chatbot Foundation — Completed

Completed:

* Project setup
* Python virtual environment
* Flask backend
* Chatbot user interface
* JavaScript chat interaction
* Chat API route
* Safety disclaimer
* Dependency file
* `.gitignore`
* Git repository initialization
* First Git commit
* GitHub push

## Phase 2: RAG Medical Chatbot — In Progress

Planned:

* LangChain
* Pinecone
* Medical documents
* Embeddings
* Vector search
* LLM-generated answers
* AWS deployment

This project is being developed as a professional AI-powered medical chatbot portfolio project using Python, Flask, LangChain, Pinecone, LLMs, GitHub, and AWS.
