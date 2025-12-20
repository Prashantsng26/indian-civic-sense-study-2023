import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils import load_and_process_data, get_kpi_metrics

# --- 1. Page Configuration & Theme ---
st.set_page_config(
    page_title="India Civic Sense Scorecard (2023)",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Tricolor Theme (Dark Mode)
st.markdown("""
<style>
    /* Main Background - Deep Navy */
    .stApp {
        background: radial-gradient(circle at center, #1a2a47 0%, #0a192f 100%);
        color: white;
    }
    
    /* GLASSMORPHISM CARD */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 20px rgba(0, 229, 255, 0.3); /* Neon Cyan Glow */
        border: 1px solid rgba(0, 229, 255, 0.5);
    }

    /* Gradient Text */
    .gradient-text {
        background: linear-gradient(90deg, #FF9933 0%, #ffffff 50%, #138808 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
    }
    
    /* Metrics Styling */
    .metric-label {
        color: #b0c4de;
        font-size: 0.9em;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .metric-value {
        font-size: 2.5em;
        font-weight: bold;
        color: white;
        margin: 5px 0;
    }
    .metric-delta {
        font-size: 1em;
        font-weight: bold;
    }
    .delta-pos { color: #00E5FF; } /* Neon Cyan for Good/Improvement */
    .delta-neg { color: #FF3333; } /* Red for Bad */
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { gap: 10px; }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        border: 1px solid rgba(255,255,255,0.1);
        color: white;
        border-radius: 20px;
        padding: 0 20px;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #FF9933, #FF9933);
        color: black;
        border: none;
    }
</style>
""", unsafe_allow_html=True)

# --- 2. Data Loading ---
df = load_and_process_data()
if df is None:
    st.error("Error: Could not load data. Please ensure 'processed_civic_data.csv' exists.")
    st.stop()

# --- 3. Dashboard Header ---
# --- 3. Dashboard Header (Hero Section) ---
st.markdown("""
<div style="text-align: center; padding: 40px 0;">
    <h1 style="font-size: 3.5em; margin-bottom: 10px;" class="gradient-text">INDIA CIVIC PULSE 2023</h1>
    <p style="font-size: 1.2em; color: #b0c4de;">A Data-Driven Deep Dive into Safety, Crime, and Cleanliness</p>
</div>
""", unsafe_allow_html=True)

# --- 4. Main Tabs ---
tab1, tab2, tab3 = st.tabs([
    "📈 Trends Analysis (The Movement)", 
    "🇮🇳 State Comparison (The Snapshot)", 
    "⭐ Final Civic Score (The Verdict)"
])

# ==============================================================================
# TAB 1: Trends Analysis
# ==============================================================================
with tab1:
    st.markdown("#### National Trends (2022 vs 2023)")
    kpi = get_kpi_metrics(df)
    
    # KPI Columns
    # KPI Custom Cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="glass-card">
            <div class="metric-label">Avg Fatalities Trend</div>
            <div class="metric-value">{kpi['Fatalities_Trend']:.1f}%</div>
            <div class="metric-delta delta-pos">⬇ Improvement</div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="glass-card">
            <div class="metric-label">Avg IPC Crime Trend</div>
            <div class="metric-value">{kpi['IPC_Trend']:.1f}%</div>
            <div class="metric-delta delta-pos">⬇ Improvement</div>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown(f"""
        <div class="glass-card">
            <div class="metric-label">Avg Cleanliness Trend</div>
            <div class="metric-value">{kpi['Cleanliness_Trend']:.1f}%</div>
            <div class="metric-delta delta-pos">⬆ Improvement</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("---")
    
    # Visualizations
    col_viz1, col_viz2 = st.columns(2)
    
    # Viz 1: Comparative Bar Chart (Fatalities Change)
    # Top 5 Improving (Lowest/Negative Change) and Bottom 5 Worsening (Highest/Positive Change)
    df_fatality_trend = df.dropna(subset=['Fatalities_Trend_YoY']).sort_values('Fatalities_Trend_YoY')
    top_5_improving = df_fatality_trend.head(5)
    bottom_5_worsening = df_fatality_trend.tail(5)
    
    # Combine for plot
    viz_df = pd.concat([top_5_improving, bottom_5_worsening])
    viz_df['Color'] = viz_df['Fatalities_Trend_YoY'].apply(lambda x: '#00E5FF' if x < 0 else '#FF3333') # Neon Cyan (Good), Red (Bad)
    
    fig_bar = go.Figure()
    fig_bar.add_trace(go.Bar(
        x=viz_df['State'],
        y=viz_df['Fatalities_Trend_YoY'],
        marker_color=viz_df['Color'],
        text=viz_df['Fatalities_Trend_YoY'].round(1).astype(str) + '%',
        textposition='auto'
    ))
    fig_bar.update_layout(
        title="Fatalities Rate % Change (Neon Mode)",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        xaxis_title="State",
        yaxis_title="% Change (YoY)"
    )
    
    with col_viz1:
        st.plotly_chart(fig_bar, use_container_width=True)
        st.info("💡 **Insight**: Neon Bars = Safe/Improvement. Red Bars = Danger/Worsening.")

    # Viz 2: Scatter / Line proxy (since we don't have full time series for all years, we simulate)
    # We can use a slope chart or just compare 2022 vs 2023 for Top 5 states
    # Or just show the Cleanliness Trend Distribution
    
    with col_viz2:
        # Let's show Cleanliness vs Crime Improvement
        fig_scatter_trend = px.scatter(
            df, 
            x="IPC_Trend_YoY", 
            y="Cleanliness_Trend_YoY",
            color="State",
            size="Population_Lakhs_2023",
            title="Correlation: Crime Trend vs Cleanliness Trend",
            labels={"IPC_Trend_YoY": "Crime Change %", "Cleanliness_Trend_YoY": "Cleanliness Change %"},
            color_discrete_sequence=px.colors.qualitative.Bold # Brighter colors for Neon theme
        )
        fig_scatter_trend.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='white')
        fig_scatter_trend.add_vline(x=0, line_dash="dash", line_color="white")
        fig_scatter_trend.add_hline(y=0, line_dash="dash", line_color="white")
        st.plotly_chart(fig_scatter_trend, use_container_width=True)


# ==============================================================================
# TAB 2: State Comparison
# ==============================================================================
with tab2:
    st.markdown("#### State Comparison (2023 Snapshot)")
    
    # 1. Choropleth Map (Crime Rate)
    # Only works if geojson is available, else we use a bubble map or just a bar map.
    # We'll use a bubble map on lat/long if we had it, but standard px.choropleth_mapbox requires geojson.
    # Fallback: Colored Bar Chart or Treemap if Map is too complex without geojson.
    # Wait, st.map is simple but needs lat/lon. px.choropleth needs geojson. 
    # For simplicity and robustness without external geojson files, we will use a Treemap to represent the "Map" logic visually.
    # OR we can use significant visuals. Let's use a nice Treemap for "Crime Intensity".
    
    st.subheader("Interactive Map: Crime Rate Across India")
    st.caption("Visualized as a Treemap allowing size comparison (Population) and Color (Crime Intensity)")
    
    fig_map = px.treemap(
        df, 
        path=['State'], 
        values='Population_Lakhs_2023',
        color='IPC_Crime_Rate_2023',
        color_continuous_scale='RdYlGn_r', # Red is High Crime (Bad), Green is Low (Good). _r reserves it? 
        # RdYlGn: Red (Low) to Green (High). We want Low Crime = Green. So we need Green to Red.
        # 'RdYlGn_r' is Green (Low) to Red (High)? Let's check. 
        # Usually RdYlGn is Red->Green. Reversed is Green->Red.
        # We want Low Value = Green, High Value = Red. 
        # So 'RdYlGn_r' (Green->Red) is correct for "Score" where High is Good. 
        # Here High Rate is Bad. So we want Low=Green, High=Red.
        # Standard RdYlGn is Red=Low, Green=High. 
        # We need Green=Low, Red=High. That is 'RdYlGn_r'.
        title="Crime Rate Intensity (Size = Population, Color = Crime Rate)"
    )
    fig_map.update_layout(paper_bgcolor='rgba(0,0,0,0)', font_color='white')
    st.plotly_chart(fig_map, use_container_width=True)

    # --- 2. Scatter Plot: All-Rounder Zone (FULL WIDTH) ---
    st.markdown("##### 🎯 Civic Performance Analysis (Quadrant View)")
    st.caption("Categorizing states based on Safety (Roads) vs Hygiene. Size = Population.")

    # Calculate Means
    mean_fatality = df['Fatalities_Rate_2023'].mean()
    mean_clean = df['Cleanliness_Score_2023'].mean()
    
    # --- ENHANCED SCATTER PLOT WITH ZONES ---
    fig_scatter = go.Figure()

    # 1. Define Zones (Background Rectangles)
    x_max = df['Fatalities_Rate_2023'].max() * 1.1
    y_max = df['Cleanliness_Score_2023'].max() * 1.1
    
    # Zone 1: Safe & Clean (Top-Left) -> Green
    fig_scatter.add_shape(type="rect",
        x0=0, y0=mean_clean, x1=mean_fatality, y1=y_max,
        fillcolor="rgba(19, 136, 8, 0.1)", line=dict(width=0), layer="below"
    )
    # Zone 2: Clean but Risky (Top-Right) -> Orange
    fig_scatter.add_shape(type="rect",
        x0=mean_fatality, y0=mean_clean, x1=x_max, y1=y_max,
        fillcolor="rgba(255, 153, 51, 0.1)", line=dict(width=0), layer="below" 
    )
    # Zone 3: Safe but Dirty (Bottom-Left) -> Blue
    fig_scatter.add_shape(type="rect",
        x0=0, y0=0, x1=mean_fatality, y1=mean_clean,
        fillcolor="rgba(51, 102, 204, 0.1)", line=dict(width=0), layer="below"
    )
    # Zone 4: Critical (Bottom-Right) -> Red
    fig_scatter.add_shape(type="rect",
        x0=mean_fatality, y0=0, x1=x_max, y1=mean_clean,
        fillcolor="rgba(255, 51, 51, 0.1)", line=dict(width=0), layer="below"
    )

    # 2. Add Scatter Points
    fig_scatter.add_trace(go.Scatter(
        x=df['Fatalities_Rate_2023'],
        y=df['Cleanliness_Score_2023'],
        mode='markers+text',
        text=df['State'],
        textposition="top center",
        marker=dict(
            size=df['Population_Lakhs_2023'],
            sizemode='area',
            sizeref=2.*df['Population_Lakhs_2023'].max()/(50.**2), # Slightly larger dots
            sizemin=6,
            color=df['Overall_Rank'],
            colorscale='Viridis_r', 
            showscale=False
        ),
        name='States'
    ))

    # 3. Add Metric Lines
    fig_scatter.add_vline(x=mean_fatality, line_dash="dash", line_color="white", opacity=0.5)
    fig_scatter.add_hline(y=mean_clean, line_dash="dash", line_color="white", opacity=0.5)

    # 4. Annotations for Zones
    fig_scatter.add_annotation(x=mean_fatality/2, y=y_max*0.95, text="✅ ALL-ROUNDER (Ideal)", showarrow=False, font=dict(color="#138808", size=16, weight="bold"))
    fig_scatter.add_annotation(x=mean_fatality + (x_max-mean_fatality)/2, y=y_max*0.95, text="⚠️ CLEAN BUT RISKY", showarrow=False, font=dict(color="#FF9933", size=14, weight="bold"))
    fig_scatter.add_annotation(x=mean_fatality/2, y=mean_clean*0.1, text="🛠️ NEEDS CLEANING", showarrow=False, font=dict(color="#3366CC", size=14, weight="bold"))
    fig_scatter.add_annotation(x=mean_fatality + (x_max-mean_fatality)/2, y=mean_clean*0.1, text="🚨 CRITICAL ATTENTION", showarrow=False, font=dict(color="#FF3333", size=16, weight="bold"))

    fig_scatter.update_layout(
        title="Civic Performance Matrix (Expanded View)",
        xaxis_title="Fatalities Rate (Lower is Better) →",
        yaxis_title="Cleanliness Score (Higher is Better) ↑",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        showlegend=False,
        height=700, # EXPLICIT HEIGHT INCREASED
        xaxis=dict(range=[0, x_max]),
        yaxis=dict(range=[0, y_max])
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    st.divider()

    # --- 3. DUMBBELL PLOT (Gap Analysis) ---
    st.markdown("##### 📏 The Gap Chart: Consistency Analysis")
    st.caption("Distance between dots shows disparity. Ideally, both dots should be to the LEFT (Rank 1).")

    # Prepare data
    gap_df = df[['State', 'Rank_Fatalities', 'Rank_Cleanliness']].copy()
    # Calculate Gap for sorting
    gap_df['Gap'] = abs(gap_df['Rank_Fatalities'] - gap_df['Rank_Cleanliness'])
    # Sort by 'Best Rank' (Min of both) or by Gap? Let's sort by Overall Rank to match leaderboard order.
    gap_df['Overall_Rank'] = df['Overall_Rank']
    gap_df = gap_df.sort_values('Overall_Rank', ascending=False) # Bottom up for chart

    fig_dumb = go.Figure()

    # Draw lines first (so they are behind dots)
    for i, row in gap_df.iterrows():
        fig_dumb.add_trace(go.Scatter(
            x=[row['Rank_Fatalities'], row['Rank_Cleanliness']],
            y=[row['State'], row['State']],
            mode='lines',
            line=dict(color='grey', width=1),
            showlegend=False,
            hoverinfo='skip'
        ))

    # Draw Safety Dots
    fig_dumb.add_trace(go.Scatter(
        x=gap_df['Rank_Fatalities'],
        y=gap_df['State'],
        mode='markers',
        name='Road Safety Rank',
        marker=dict(color='#FF3333', size=10), # Red for Safety
    ))

    # Draw Cleanliness Dots
    fig_dumb.add_trace(go.Scatter(
        x=gap_df['Rank_Cleanliness'],
        y=gap_df['State'],
        mode='markers',
        name='Cleanliness Rank',
        marker=dict(color='#138808', size=10), # Green for Hygiene
    ))

    fig_dumb.update_layout(
        title="Rank Gap Analysis (Left is Better)",
        xaxis_title="Rank (1 = Best, 35 = Worst)",
        yaxis_title="State",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        height=800, # Tall enough for all states
        xaxis=dict(range=[0, 36]),
        margin=dict(l=150) # Space for state names
    )
    st.plotly_chart(fig_dumb, use_container_width=True)
    
    st.divider()
    
    # --- 4. Leaderboards (Side by Side) ---
    col_lead1, col_lead2 = st.columns(2)
    
    with col_lead1:
        st.markdown("##### 🏆 Cleanliness Top 10")
        top_10_clean = df.sort_values('Cleanliness_Score_2023', ascending=False).head(10)[['State', 'Cleanliness_Score_2023']]
        st.dataframe(top_10_clean, hide_index=True)
        
    with col_lead2:
        st.markdown("##### ⚠️ Need Attention (Cleanliness Bottom 5)")
        bot_5_clean = df.sort_values('Cleanliness_Score_2023', ascending=True).head(5)[['State', 'Cleanliness_Score_2023']]
        st.dataframe(bot_5_clean, hide_index=True)


# ==============================================================================
# TAB 3: Final Civic Sense Score
# ==============================================================================
with tab3:
    st.markdown("#### ⭐ Final Civic Sense Score (The Verdict)")
    
    # Winner Card
    winner = df.sort_values('Overall_Rank').iloc[0]
    
    st.markdown(f"""
    <div style="background: linear-gradient(90deg, #FF9933 0%, #ffffff 50%, #138808 100%); padding: 5px; border-radius: 10px; margin-bottom: 20px;">
        <div style="background-color: #0a192f; padding: 20px; border-radius: 8px; text-align: center;">
            <h2 style="color: white !important; margin:0;">🏆 India's #1 Civic Sense State: <span style="color: #FF9933; font-size: 1.5em;">{winner['State']}</span></h2>
            <p style="font-size: 1.2em; margin-top: 10px;">Weighted Score: <strong>{winner['Final_Weighted_Score']:.2f}</strong> (Lower is Better)</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col_final1, col_final2 = st.columns([2, 1])
    
    with col_final1:
        # Visualization 2: Component Breakdown for Top 5
        top_5_overall = df.sort_values('Overall_Rank').head(5)
        
        # Normalize scores for visualization (stack rank contribution)
        # We'll graph the Ranks themselves to show "Contribution to Score"
        # Since Score = Sum of Weighted Ranks, showing the stack of weighted ranks explains the score perfect.
        
        top_5_overall['W_Fatalities'] = top_5_overall['Rank_Fatalities'] * 0.35
        top_5_overall['W_Cleanliness'] = top_5_overall['Rank_Cleanliness'] * 0.35
        top_5_overall['W_Crime'] = top_5_overall['Rank_Crime'] * 0.30
        
        fig_stack = go.Figure(data=[
            go.Bar(name='Fatalities Rank (35%)', x=top_5_overall['State'], y=top_5_overall['W_Fatalities'], marker_color='#FF3333'), # Red (Fatalities)
            go.Bar(name='Cleanliness Rank (35%)', x=top_5_overall['State'], y=top_5_overall['W_Cleanliness'], marker_color='#138808'), # Green (Cleanliness)
            go.Bar(name='Crime Rank (30%)', x=top_5_overall['State'], y=top_5_overall['W_Crime'], marker_color='#3366CC') # Blue (Crime)
        ])
        
        fig_stack.update_layout(
            barmode='stack',
            title="Why they won? Breakdown of Weighted Score (Smaller Bar = Better)",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            yaxis_title="Weighted Score Contribution"
        )
        st.plotly_chart(fig_stack, use_container_width=True)

        # ----------------------------------------------------------------------
        # NEW: Radar Chart (Spider Plot) for State Profile
        # ----------------------------------------------------------------------
        # ----------------------------------------------------------------------
        # NEW: Grouped Bar Chart (Simpler comparison)
        # ----------------------------------------------------------------------
        st.markdown("#### 📊 Performance Gap: Winner vs. Average")
        st.caption("How much better is the winner? (Side-by-side comparison)")
        
        # Prepare Data
        # We need to normalize Ranks to 0-100 Scale where 100 is Best (Rank 1).
        max_rank_crime = df['Rank_Crime'].max()
        max_rank_fatality = df['Rank_Fatalities'].max()
        max_rank_clean = df['Rank_Cleanliness'].max()
        
        def normalize_rank(rank, max_rank):
            return 100 * (1 - (rank - 1) / (max_rank - 1))
            
        categories = ['Safety (Crime)', 'Road Safety', 'Cleanliness']
        
        # Winner Scores
        winner_scores = [
            normalize_rank(winner['Rank_Crime'], max_rank_crime),
            normalize_rank(winner['Rank_Fatalities'], max_rank_fatality),
            normalize_rank(winner['Rank_Cleanliness'], max_rank_clean)
        ]
        
        # Average Scores (Top 5 Avg)
        top5 = df.sort_values('Overall_Rank').head(5)
        avg_scores = [
            normalize_rank(top5['Rank_Crime'].mean(), max_rank_crime),
            normalize_rank(top5['Rank_Fatalities'].mean(), max_rank_fatality),
            normalize_rank(top5['Rank_Cleanliness'].mean(), max_rank_clean)
        ]
        
        fig_pulse = go.Figure()

        # Average Line (Background Pulse)
        fig_pulse.add_trace(go.Scatter(
            x=categories, 
            y=avg_scores, 
            mode='lines+markers',
            name="Top 5 Average",
            line=dict(color='#D500F9', width=4, dash='dot'), # Neon Purple Dotted
            marker=dict(size=12, color='#D500F9', symbol='circle')
        ))

        # Winner Line (Main Pulse)
        fig_pulse.add_trace(go.Scatter(
            x=categories, 
            y=winner_scores, 
            mode='lines+markers',
            name=f"Winner ({winner['State']})",
            line=dict(color='#00E5FF', width=5), # Neon Cyan Solid
            marker=dict(size=15, color='#00E5FF', symbol='diamond', line=dict(width=2, color='white'))
        ))

        fig_pulse.update_layout(
            title="Performance Pulse (Line Profile)",
            yaxis_title="Normalized Score (100 = Perfect)",
            xaxis_title="Metric Category",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            hovermode="x unified",
            yaxis=dict(range=[0, 110]), # Fixed range for consistency
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        
        st.plotly_chart(fig_pulse, use_container_width=True)

    with col_final2:
        st.markdown("##### 📜 Official Leaderboard")
        leaderboard = df.sort_values('Overall_Rank')[['Overall_Rank', 'State', 'Final_Weighted_Score']]
        
        # Convert Leaderboard to Horizontal Bar Chart for better visual impact
        leaderboard = leaderboard.sort_values('Final_Weighted_Score', ascending=False) # Best on top (Bar chart default bottom-up, so reverse to put low score on top? No, usually horizontal bar puts top on top.)
        # Wait, Plotly express bar horizontal: y is category.
        # We want Rank 1 (Lowest Score) on top.
        
        fig_leaderboard = px.bar(
            leaderboard.head(10),
            x="Final_Weighted_Score",
            y="State",
            orientation='h',
            text="Final_Weighted_Score",
            title="Top 10 States by Civic Sense Score (Lower is Better)",
            color="Final_Weighted_Score",
            color_continuous_scale='Viridis_r'
        )
        fig_leaderboard.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            yaxis={'categoryorder':'total descending'} # Puts smallest score at bottom? We want Smallest Score (Best) at Top.
            # Total descending means Largest Value at Top. We want Smallest Value at Top.
            # So 'total ascending'.
        )
        fig_leaderboard.update_layout(yaxis={'categoryorder':'total ascending'}) 
        fig_leaderboard.update_traces(texttemplate='%{text:.2f}', textposition='inside')
        st.plotly_chart(fig_leaderboard, use_container_width=True)

st.sidebar.text_area("✍️ Analyst Notes", height=200, placeholder="Write your observations here (e.g., 'Maharashtra acts as an outlier in cleanliness vs safety...')")
st.sidebar.info("Developed for the India Civic Sense Scorecard Project 2023.")
