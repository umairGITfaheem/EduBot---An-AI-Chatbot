# EduBot — AI Chatbot for Student Support

## Prerequisites

- Python 3.13+
- pip
- PowerShell (Windows)

---

## Project Structure

```
ai_chatbot/
│
├── training_data.csv       # Labelled dataset (250 rows)
├── train_model.py          # ML model training script
├── test_model.py           # Model verification script
├── knowledge_base.py       # Structured FAQ responses
├── app.py                  # Flask backend API
├── metrics_logger.py       # Interaction logging
├── evaluate.py             # Performance evaluation
├── survey_analysis.py      # Survey results analysis
├── frontend/index.html     # Frontend chat interface
├── requirements.txt        # Python dependencies
│
├── chatbot_model.pkl       # Saved ML model (generated)
├── model_summary.json      # Model metadata (generated)
├── interaction_logs.csv    # Chat logs (generated)
└── evaluation_summary.json # Eval report (generated)
```

---

## Setup Instructions

### Step 1 — Clone or download the project

Place all project files in a single folder, for example:

```
C:\Users\<your-name>\Downloads\ai_chatbot\
```

### Step 2 — Create a virtual environment

Open PowerShell inside the project folder and run:

```powershell
python -m venv venv
```

### Step 3 — Activate the virtual environment

```powershell
venv\Scripts\Activate.ps1
```

You should see `(venv)` appear at the start of the terminal prompt.

### Step 4 — Install dependencies

```powershell
pip install -r requirements.txt
```

If numpy fails to install, run:

```powershell
pip install numpy --only-binary=:all:
pip install -r requirements.txt
```

### Step 5 — Train the ML model

```powershell
python train_model.py
```

This will generate `chatbot_model.pkl` and `model_summary.json` in the project folder.

### Step 6 — Verify the model (optional)

```powershell
python test_model.py
```

You should see predicted intents and confidence scores for sample queries.

### Step 7 — Start the Flask backend

```powershell
python app.py
```

You should see:

```
Model loaded: Logistic Regression | Accuracy: 90.00%
 * Running on http://127.0.0.1:5000
```

Keep this terminal open.

### Step 8 — Open the frontend

Open a new File Explorer window, navigate to the project folder, and double-click `index.html`.

The chatbot will open in your default browser and connect to the Flask backend automatically.

---

## Running the Evaluation

### Log interactions

Interactions are logged automatically to `interaction_logs.csv` once the Flask server is running and the chatbot is used.

### Generate performance report

```powershell
python evaluate.py
```

### Analyse survey responses

Place your exported Google Forms CSV in the project folder as `survey_responses.csv`, then run:

```powershell
python survey_analysis.py
```

---

## API Endpoints

| Method | Endpoint | Description                      |
| ------ | -------- | -------------------------------- |
| GET    | /health  | Check if server is running       |
| GET    | /intents | List all supported intents       |
| POST   | /chat    | Send a query, receive a response |
| POST   | /profile | Save student profile             |

### Example chat request

```json
POST http://127.0.0.1:5000/chat
Content-Type: application/json

{
  "query": "What courses do you offer?",
  "profile": {
    "qualification": "commerce",
    "interest": "business"
  }
}
```

### Example response

```json
{
  "intent": "courses",
  "confidence": 78.43,
  "response": "We offer the following programs...",
  "response_time_ms": 4.21
}
```

---

## Supported Intents

| Intent         | Example query                            |
| -------------- | ---------------------------------------- |
| courses        | What programs do you offer?              |
| fees           | How much is the tuition fee?             |
| admissions     | What documents are needed for admission? |
| placements     | What is the placement rate?              |
| recommendation | Which course should I choose?            |

---

## Notes

- The Flask backend must be running before opening `index.html`
- Both terminals (backend + browser) must remain open during use
- The virtual environment must be active whenever running any Python script
- `chatbot_model.pkl` must exist before starting `app.py` — run `train_model.py` first if it is missing
