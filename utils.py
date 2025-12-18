import pandas as pd
import numpy as np

def load_and_process_data(filepath='processed_civic_data.csv'):
    """
    Loads the processed data, handles missing values, and strictly implements
    the ranking and scoring logic for the dashboard.
    """
    try:
        df = pd.read_csv(filepath)
    except FileNotFoundError:
        return None

    # --- 1. Data Cleaning & Type Conversion ---
    # Ensure relevant columns are numeric
    cols_to_numeric = [
        'IPC_Crimes_2023', 'Fatalities_2023', 'Cleanliness_Score_2023',
        'Population_Lakhs_2023', 'IPC_2022', 'Fatalities_2022', 'Cleanliness_Score_2022',
        'IPC_Crime_Rate_2023', 'Fatalities_Rate_2023'
    ]
    
    for col in cols_to_numeric:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Drop rows where state is missing or purely empty
    df = df.dropna(subset=['State'])

    # --- 2. Recalculate Rates (Normalization) if needed ---
    # We will trust existing rates but ensure they exist
    # If rates are missing but raw data exists, calculate them
    if 'IPC_Crime_Rate_2023' not in df.columns or df['IPC_Crime_Rate_2023'].isnull().all():
         df['IPC_Crime_Rate_2023'] = (df['IPC_Crimes_2023'] / (df['Population_Lakhs_2023'] * 100000)) * 100000 
         # Wait, Population_Lakhs. 1 Lakh = 100,000. 
         # Rate = (Crimes / (Pop_Lakhs * 100,000)) * 100,000 = Crimes / Pop_Lakhs. 
         # This seems wrong standard. Usually rate is per 100,000 people.
         # Formula: (Count / Population) * 100,000.
         # If Pop is in Lakhs, Population = Pop_Lakhs * 100,000.
         # Rate = (Count / (Pop_Lakhs * 100000)) * 100000 = Count / Pop_Lakhs.
         # Simple check: 100 crimes in 1 Lakh people (100,000) -> Rate is 100. count/1 = 100. Correct.
         df['IPC_Crime_Rate_2023'] = df['IPC_Crimes_2023'] / df['Population_Lakhs_2023']
    
    if 'Fatalities_Rate_2023' not in df.columns or df['Fatalities_Rate_2023'].isnull().all():
        df['Fatalities_Rate_2023'] = df['Fatalities_2023'] / df['Population_Lakhs_2023']

    # --- 3. Trends Calculation (YoY) ---
    # If trends are missing, calculate them
    if 'Fatalities_Trend_YoY' not in df.columns or df['Fatalities_Trend_YoY'].isnull().all():
        # Avoid division by zero
        df['Fatalities_Trend_YoY'] = ((df['Fatalities_2023'] - df['Fatalities_2022']) / df['Fatalities_2022']) * 100
    
    # --- 4. Ranking Logic (The Core Requirement) ---
    # Filter for ranking: We need rows with valid data for all 3 metrics to give a fair rank.
    # However, to show as much data as possible, we might rank independently first.
    
    # Metric 1: IPC Crime Rate (Lower is Rank 1)
    # ascending=True means smallest value gets Rank 1.
    df['Rank_Crime'] = df['IPC_Crime_Rate_2023'].rank(ascending=True, method='min')

    # Metric 2: Fatalities Rate (Lower is Rank 1)
    df['Rank_Fatalities'] = df['Fatalities_Rate_2023'].rank(ascending=True, method='min')

    # Metric 3: Cleanliness Score (Higher is Rank 1)
    # ascending=False means largest value gets Rank 1.
    df['Rank_Cleanliness'] = df['Cleanliness_Score_2023'].rank(ascending=False, method='min')

    # --- 5. Final Weighted Score Calculation ---
    # Formula: (R_Fatalities * 0.35) + (R_Cleanliness * 0.35) + (R_Crime * 0.30)
    # Weighted Score should be Low if Ranks are Top (1, 1, 1). Low Score = Best.
    
    df['Final_Weighted_Score'] = (
        (df['Rank_Fatalities'] * 0.35) + 
        (df['Rank_Cleanliness'] * 0.35) + 
        (df['Rank_Crime'] * 0.30)
    )

    # Overall Rank
    # Lowest Weighted Score = Rank 1
    df['Overall_Rank'] = df['Final_Weighted_Score'].rank(ascending=True, method='min')

    return df

def get_kpi_metrics(df):
    """
    Calculates national average trends for the KPI boxes.
    """
    # National Avg Change = Sum(2023) - Sum(2022) / Sum(2022) ? 
    # Or Average of state changes? Usually "All-India" implies aggregate change.
    
    metrics = {}
    
    # Fatalities Trend
    total_fat_23 = df['Fatalities_2023'].sum()
    total_fat_22 = df['Fatalities_2022'].sum()
    if total_fat_22 > 0:
        metrics['Fatalities_Trend'] = ((total_fat_23 - total_fat_22) / total_fat_22) * 100
    else:
        metrics['Fatalities_Trend'] = 0

    # IPC Trend
    total_ipc_23 = df['IPC_Crimes_2023'].sum()
    total_ipc_22 = df['IPC_2022'].sum()
    if total_ipc_22 > 0:
        metrics['IPC_Trend'] = ((total_ipc_23 - total_ipc_22) / total_ipc_22) * 100
    else:
        metrics['IPC_Trend'] = 0
        
    # Cleanliness Trend (Average of State Scores vs Average? Or Sum?)
    # Cleanliness scores are arbitrary points, sum might be valid if num states is same.
    # Let's use Average Score change.
    avg_clean_23 = df['Cleanliness_Score_2023'].mean()
    avg_clean_22 = df['Cleanliness_Score_2022'].mean()
    if avg_clean_22 > 0:
        metrics['Cleanliness_Trend'] = ((avg_clean_23 - avg_clean_22) / avg_clean_22) * 100
    else:
        metrics['Cleanliness_Trend'] = 0
        
    return metrics
