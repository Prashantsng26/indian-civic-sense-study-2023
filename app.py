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
    initial_sidebar_state="collapsed"
)

# Custom CSS for Tricolor Theme (Dark Mode)
st.markdown("""
<style>
    /* Main Background - Deep Navy */
    .stApp {
        background-color: #0a192f;
        color: white;
    }
    
    /* Headers - Saffron */
    h1, h2, h3 {
        color: #FF9933 !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Metrics - Green Accents for positive */
    div[data-testid="stMetricValue"] {
        color: #ffffff;
    }
    
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 20px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #112240;
        border-radius: 4px 4px 0px 0px;
        color: white;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background-color: #FF9933; /* Saffron Active Tab */
        color: black;
    }
    
    /* Card/Container Styling */
    .metric-card {
        background-color: #112240;
        border: 1px solid #233554;
        padding: 20px;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    
    /* Custom Classes */
    .highlight-green { color: #138808; font-weight: bold; }
    .highlight-red { color: #FF3333; font-weight: bold; }
    .highlight-saffron { color: #FF9933; font-weight: bold; }
    
</style>
""", unsafe_allow_html=True)

# --- 2. Data Loading ---
df = load_and_process_data()
if df is None:
    st.error("Error: Could not load data. Please ensure 'processed_civic_data.csv' exists.")
    st.stop()

# --- 3. Dashboard Header ---
st.title("🇮🇳 India Civic Sense Scorecard (2023)")
st.markdown("### A Data-Driven Analysis of Crime, Safety, and Cleanliness Across States")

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
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            label="Avg Fatalities Trend (YoY)", 
            value=f"{kpi['Fatalities_Trend']:.1f}%",
            delta=f"{kpi['Fatalities_Trend']:.1f}%",
            delta_color="inverse" # Negative is good (Green) for fatalities
        )
    with col2:
        st.metric(
            label="Avg IPC Crime Trend (YoY)", 
            value=f"{kpi['IPC_Trend']:.1f}%",
            delta=f"{kpi['IPC_Trend']:.1f}%",
            delta_color="inverse" # Negative is good
        )
    with col3:
        st.metric(
            label="Avg Cleanliness Trend (YoY)", 
            value=f"{kpi['Cleanliness_Trend']:.1f}%",
            delta=f"{kpi['Cleanliness_Trend']:.1f}%",
            delta_color="normal" # Positive is good
        )
        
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
    viz_df['Color'] = viz_df['Fatalities_Trend_YoY'].apply(lambda x: '#138808' if x < 0 else '#FF3333') # Green if negative (improved), Red if positive
    
    fig_bar = go.Figure()
    fig_bar.add_trace(go.Bar(
        x=viz_df['State'],
        y=viz_df['Fatalities_Trend_YoY'],
        marker_color=viz_df['Color'],
        text=viz_df['Fatalities_Trend_YoY'].round(1).astype(str) + '%',
        textposition='auto'
    ))
    fig_bar.update_layout(
        title="Fatalities Rate % Change (2023 vs 2022) - Best & Worst Movers",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        xaxis_title="State",
        yaxis_title="% Change (YoY)"
    )
    
    with col_viz1:
        st.plotly_chart(fig_bar, use_container_width=True)
        st.info("💡 **Insight**: Green bars indicate a *reduction* in road fatalities (Improvement). Red bars indicate an *increase*.")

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
            labels={"IPC_Trend_YoY": "Crime Change % (Lower is Better)", "Cleanliness_Trend_YoY": "Cleanliness Change % (Higher is Better)"}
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

    col_comp1, col_comp2 = st.columns([2, 1])
    
    with col_comp1:
        # 2. Scatter Plot: All-Rounder Zone
        st.markdown("##### 🎯 The All-Rounder Zone")
        # 2. Scatter Plot: Quadrant Analysis (The All-Rounder Zone)
        st.markdown("##### 🎯 Civic Performance Analysis (Quadrant View)")
        st.caption("Categorizing states based on Safety (Roads) vs Hygiene.")

        # Calculate Means for quadrants
        mean_fatality = df['Fatalities_Rate_2023'].mean()
        mean_clean = df['Cleanliness_Score_2023'].mean()
        
        # Determine Quadrant for color/coloring (Optional, but let's stick to state colors to maintain identity, 
        # but we will limit labels to avoid clutter)
        
        fig_scatter = px.scatter(
            df,
            x="Fatalities_Rate_2023",
            y="Cleanliness_Score_2023",
            color="State",
            size="Population_Lakhs_2023",
            hover_name="State",
            # text="State", # REMOVED global text to fix clutter
            title="Fatalities Rate vs. Cleanliness Score"
        )
        
        # Add Quadrant Lines
        fig_scatter.add_vline(x=mean_fatality, line_dash="dash", line_color="grey")
        fig_scatter.add_hline(y=mean_clean, line_dash="dash", line_color="grey")
        
        # Add Quadrant Annotations (The "Story")
        # Top Left: Low Fatality, High Cleanliness (BEST)
        fig_scatter.add_annotation(
            x=mean_fatality * 0.5, y=df['Cleanliness_Score_2023'].max(),
            text="🌟 ALL-ROUNDERS<br>(Safe & Clean)", showarrow=False,
            font=dict(size=14, color="#138808"), align="center"
        )
        # Top Right: High Fatality, High Cleanliness
        fig_scatter.add_annotation(
            x=df['Fatalities_Rate_2023'].max(), y=df['Cleanliness_Score_2023'].max(),
            text="⚠️ CLEAN BUT RISKY<br>(Good Hygiene, Bad Roads)", showarrow=False,
            font=dict(size=12, color="#FF9933"), align="center"
        )
        # Bottom Left: Low Fatality, Low Cleanliness
        fig_scatter.add_annotation(
            x=mean_fatality * 0.5, y=df['Cleanliness_Score_2023'].min(),
            text="🧹 NEEDS CLEANING<br>(Safe but Dirty)", showarrow=False,
            font=dict(size=12, color="#3366CC"), align="center"
        )
        # Bottom Right: High Fatality, Low Cleanliness (WORST)
        fig_scatter.add_annotation(
            x=df['Fatalities_Rate_2023'].max(), y=df['Cleanliness_Score_2023'].min(),
            text="🚨 CRITICAL ATTENTION<br>(Unsafe & Dirty)", showarrow=False,
            font=dict(size=14, color="#FF3333"), align="center"
        )
        
        # Only label interesting points (e.g., The outliers or the Winner) to avoid clutter
        # Or just let user hover. Hover is better for "Cleanliness".
        # Let's label the Winner and maybe top/bottom outliers.
        
        winner_row = df.sort_values('Final_Weighted_Score').iloc[0]
        fig_scatter.add_annotation(
            x=winner_row['Fatalities_Rate_2023'], y=winner_row['Cleanliness_Score_2023'],
            text=f"🏆 {winner_row['State']}", showarrow=True, arrowhead=1,
            ax=0, ay=-40, font=dict(color="white", size=12, weight="bold")
        )

        fig_scatter.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', 
            plot_bgcolor='rgba(0,0,0,0)', 
            font_color='white',
            showlegend=False, # Hiding legend as it's too big, hover is enough
            xaxis_title="Fatalities Rate (Lower is Better) →",
            yaxis_title="Cleanliness Score (Higher is Better) ↑"
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
        
    with col_comp2:
        # 3. Leaderboards
        st.markdown("##### 🏆 Cleanliness Top 10")
        top_10_clean = df.sort_values('Cleanliness_Score_2023', ascending=False).head(10)[['State', 'Cleanliness_Score_2023']]
        st.dataframe(top_10_clean, hide_index=True)
        
        st.markdown("##### ⚠️ Need Attention (Bottom 5)")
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
        st.markdown("#### 🕸️ State Performance Profile (Radar Chart)")
        st.caption("Comparing the 'Winner' vs 'National Average' shape. Outward (100) is Perfect.")
        
        # Prepare Data for Radar Plot
        # We need to normalize Ranks to 0-100 Scale where 100 is Best (Rank 1).
        # Score = 100 * (1 - (Rank - 1) / (Max_Rank - 1))
        
        max_rank_crime = df['Rank_Crime'].max()
        max_rank_fatality = df['Rank_Fatalities'].max()
        max_rank_clean = df['Rank_Cleanliness'].max()
        
        # Helper to normalize
        def normalize_rank(rank, max_rank):
            return 100 * (1 - (rank - 1) / (max_rank - 1))
            
        # 1. Winner Data
        winner_stats = [
            normalize_rank(winner['Rank_Crime'], max_rank_crime),
            normalize_rank(winner['Rank_Fatalities'], max_rank_fatality),
            normalize_rank(winner['Rank_Cleanliness'], max_rank_clean)
        ]
        
        # 2. Average Data (Hypothetical Average State - usually Rank ~ Count/2)
        # Or let's take the Top 5 Average
        top5 = df.sort_values('Overall_Rank').head(5)
        avg_stats = [
            normalize_rank(top5['Rank_Crime'].mean(), max_rank_crime),
            normalize_rank(top5['Rank_Fatalities'].mean(), max_rank_fatality),
            normalize_rank(top5['Rank_Cleanliness'].mean(), max_rank_clean)
        ]
        
        categories = ['Safety (Crime)', 'Road Safety', 'Cleanliness']
        
        fig_radar = go.Figure()
        
        fig_radar.add_trace(go.Scatterpolar(
            r=winner_stats,
            theta=categories,
            fill='toself',
            name=f"Winner ({winner['State']})",
            line_color='#FF9933'
        ))
        
        fig_radar.add_trace(go.Scatterpolar(
            r=avg_stats,
            theta=categories,
            fill='toself',
            name='Top 5 Average',
            line_color='#138808',
            opacity=0.5
        ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )
            ),
            showlegend=True,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title="Balanced Performance: How the Winner compares to the Best"
        )
        
        st.plotly_chart(fig_radar, use_container_width=True)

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

st.sidebar.info("Developed for the India Civic Sense Scorecard Project 2023.")
