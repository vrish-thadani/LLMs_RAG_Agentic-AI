# VoiceCare – Speech-to-Text and Sentiment Analysis Platform

**B.Tech Computer Science Project | Case Study No. 137**

- **Student Name:** Vrish Thadani
- **Roll Number:** 150096724020
- **Subjects:** Natural Language Processing (NLP), Speech Recognition, Sentiment Analysis, Deep Learning
- **Industry Domain:** Customer Service Analytics

---

## 1. Project Overview

**VoiceCare** is an AI-powered customer support conversation analytics platform designed to demonstrate how recorded customer service calls are transcribed, analysed for sentiment, and transformed into actionable customer satisfaction reports.

In Case Study No. 137, a customer support company receives approximately **30,000 telephone calls per month** and maintains an archive of **90,000 recorded conversations** (**12,000 total hours**, **8 minutes** average call duration) across **English, Hindi, and Marathi**.

This prototype operates on a preloaded local database of **50 fictional customer call records** (`data/conversations.json`) and demonstrates:
- Simulated Speech-to-Text transcription review
- Sentiment classification (**Positive**, **Negative**, **Neutral**)
- Customer satisfaction mapping (**Satisfied**, **Dissatisfied**, **Neutral**)
- Interactive management analytics and CSV reporting

---

## 2. Technology Stack

- **Language:** Python 3.12
- **Frontend & UI:** Streamlit, Custom CSS (`assets/style.css`)
- **Data Processing:** Pandas
- **Visualizations:** Plotly Express
- **Dataset Storage:** Local JSON (`data/conversations.json`)

---

## 3. Project Structure

```text
LLM_FINAL/
├── app.py                  # Main Streamlit application & all dashboard pages
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── data/
│   └── conversations.json  # 50 preloaded fictional customer call records
└── assets/
    └── style.css           # Clean enterprise SaaS styling
```

---

## 4. Implemented Features

1. **Overview Dashboard:**
   - Displays Case Study 137 company archive statistics (`90,000` recordings, `12,000` hours, `8` min avg duration, `30,000` monthly calls).
   - Displays live demonstration statistics from the `50` preloaded records, including Sentiment Distribution (donut chart), Language Distribution (bar chart), and Recent Analysed Calls.
2. **Conversation History:**
   - Searchable by **Call ID** or **Customer Name**.
   - Filterable by **Sentiment**, **Language**, and **Customer Issue**.
   - **View Analysis** button displays simulated Speech-to-Text status, transcribed conversation, detected language, sentiment result, customer satisfaction, and confidence score.
3. **Sentiment Analytics:**
   - Language-wise sentiment distribution, most common customer complaints, customer satisfaction percentage, sentiment trends over time, and **CSV report export**.
4. **Model Evaluation (Case Study 137):**
   - Compares **Model A** (18% WER, 78% Accuracy), **Model B** (12% WER, 86% Accuracy), and **Model C** (9% WER, 91% Accuracy), highlighting **Model C** as the best-performing model.
5. **Dataset Information & About Project:**
   - Explains the 12,000-hour multilingual corpus calculation (`90,000 × 8 / 60 = 12,000 hours`) and real-world challenges such as background noise and regional accents.

---

## 5. Setup & Run Instructions (macOS)

1. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```
   Open the local URL shown in the terminal (e.g., `http://localhost:8501` or `http://localhost:8503`).
