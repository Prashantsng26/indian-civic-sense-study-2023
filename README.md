# 🇮🇳 India Civic Sense Scorecard (2023)

> **A Data-Driven Approach to Quantifying "Civic Sense" Across Indian States.**

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

## 📄 Overview

The **India Civic Sense Scorecard** is an interactive analytical dashboard that visualizes and ranks Indian states based on three critical pillars of public behavior: **Safety (Crime)**, **Road Discipline**, and **Cleanliness**.

By synthesizing disparate government datasets into a single weighted score, this project questions: *Which state prioritizes civic responsibility the most?*

## 🎯 Problem Statement

"Civic Sense" is often discussed anecdotally but rarely measured empirically. This project aims to bridge that gap by aggregating verifiable data points to create a "Civic Sense Index." The goal is to highlight states that excel in maintaining public order, safety, and hygiene, while identifying areas that need improvement.

## 📊 Methodology

The dashboard calculates a **Final Weighted Score** for each state. A **lower score indicates better performance** (similar to a ranking system).

The customized formula used is:

$$ \text{Score} = (0.35 \times \text{Fatalities Rank}) + (0.35 \times \text{Cleanliness Rank}) + (0.30 \times \text{Crime Rank}) $$

### Key Metrics & Weights

| Component | Weight | Metric Used | Rationale |
| :--- | :--- | :--- | :--- |
| **Road Safety** | **35%** | **Road Accident Fatalities Rate** (Deaths per 100 Accidents) | Indicates adherence to traffic rules (helmets, seatbelts, speed limits). |
| **Cleanliness** | **35%** | **Citizen Voice Score** (Swachh Survekshan) | Reflects public participation in hygiene and waste management. |
| **Public Safety** | **30%** | **IPC Crime Rate** (Cases per Lakh Population) | Reflects general law-abiding behavior and public order. |

*Note: For Cleanliness, a Higher Rank is better, so it is inverted for the final score calculation (i.e., Rank 1 contributing the least penalty).*

## � Data Sources

The project relies on authentic government data from the year 2022-2023:
1.  **Road Safety**: Ministry of Road Transport and Highways (MoRTH) - *Road Accidents in India 2022*.
2.  **Crime Statistics**: National Crime Records Bureau (NCRB) - *Crime in India 2022*.
3.  **Cleanliness**: Ministry of Housing and Urban Affairs - *Swachh Survekshan 2023 Reports*.

## 🚀 Features

## 🚀 Features (New "Neon Update")

### 1. 🎨 Premium "Neon Glassmorphism" UI
*   **Immersive Design**: A Deep Navy Radial Gradient background with **Frosted Glass Cards**.
*   **Interactive Elements**: Metrics cards glow **Neon Cyan** on hover.
*   **Hero Header**: A dynamic, gradient-text welcome screen.

### 2. 📈 Trends Analysis (Tab 1)
*   **Interactive Metric Cards**: Custom HTML widgets tracking YoY improvements.
*   **Neon Bar Charts**: Visualizing "Most Improved" states with Neon Cyan/Red indicators.

### 3. 🗺️ State Analysis (Tab 2)
*   **Civic Performance Matrix**: A full-width scatter plot with colored background zones (Green/Red/Amber) to instantly classify states as "All-Rounders" or "Risky".
*   **Rank Gap Chart (Dumbbell Plot)**: A clean visualization showing the disparity between Road Safety Rank and Cleanliness Rank.

### 4. 🏆 Scorecard & Verdict (Tab 3)
*   **Performance Pulse Chart**: A high-tech line profile chart comparing the **Winner** vs **National Average**.
*   **Analyst Notes Sidebar**: A persistent scratchpad for users to jot down observations while browsing.

## 🛠️ Installation & Setup

Follow these steps to run the dashboard locally:

### Prerequisites
*   Python 3.8 or higher
*   pip (Python Package Manager)

### Step 1: Clone the Repository
```bash
git clone https://github.com/Prashantsng26/indian-civic-sense-study-2023.git
cd indian-civic-sense-study-2023
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
# OR manually install key libraries
pip install streamlit pandas plotly
```

### Step 3: Run the Application
```bash
streamlit run app.py
```
The application will launch in your default web browser at `http://localhost:8501`.

## 📂 Project Structure

```
├── app.py                     # Main Streamlit application entry point
├── utils.py                   # Helper functions for data processing & ranking logic
├── processed_civic_data.csv   # The cleaned and merged dataset used for the app
├── README.md                  # Project documentation
└── [Data Files/*.csv]         # Raw data files (kept for reference)
```

## 🔮 Future Scope

*   **Real-time Data Integration**: Connecting to live government APIs if available.
*   **Sentiment Analysis**: Analyzing social media sentiment regarding civic issues.
*   **City-Level Granularity**: Expanding the analysis from State-level to City-level for deeper insights.

---
*Created by [Prashant Singh](https://github.com/Prashantsng26)*
