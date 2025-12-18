# India Civic Sense Scorecard (2023) 🇮🇳

An interactive web dashboard that visualizes and ranks Indian States based on "Civic Sense" metrics. This project empowers users to explore data on Crime, Road Safety, and Cleanliness through a Tricolor-themed interface.

## 📊 Overview
The dashboard calculates a **Final Weighted Score** for each state using the following logic (lower score is better):
*   **35% Weight**: Road Fatalities Rate (Lower Rank = Better)
*   **35% Weight**: Cleanliness/Citizen Voice Score (Higher Rank = Better)
*   **30% Weight**: IPC Crime Rate (Lower Rank = Better)

## 🚀 Key Features
1.  **Trends Analysis**: View National KPIs and identifying the most improved states in road safety.
2.  **State Comparison**: Interactive Treemap for Crime Rate and a Scatter Plot identifying "All-Rounder" states.
3.  **Final Scorecard**: A weighted leaderboard revealing the #1 State in Civic Sense.

## 🛠️ Installation & Setup

### Prerequisites
*   Python 3.8+
*   pip

### 1. Installation
Install the required libraries:
```bash
pip install streamlit pandas plotly
```

### 2. Running the App
Navigate to the project directory and run:
```bash
cd "/Users/prashantsingh/Desktop/Desktop - Prashant’s MacBook Air/DataAnalyst/Project2"
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

## 📂 Project Structure
*   `app.py`: Main application code (UI and Visualizations).
*   `utils.py`: Data processing and scoring logic.
*   `processed_civic_data.csv`: Source dataset.
*   `README.md`: Project documentation.

## 🎨 Theme
The dashboard features a custom **Dark Mode** with a **Tricolor** palette:
*   **Saffron (#FF9933)**: Headers and Highlights
*   **White/Light**: Text
*   **Green (#138808)**: Positive Metrics
*   **Navy Blue (#0a192f)**: Background
