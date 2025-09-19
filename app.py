from dash import Dash, html, dcc, Input, Output
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest

# Load the processed data
df = pd.read_csv('./data/processed/cleaned_wc_data.csv')

# Clean the Year column
df = df.dropna(subset=['Year'])
df['Year'] = df['Year'].astype(int)

# Calculate overall stats for KPI cards
total_matches = len(df)
total_host_matches = len(df[df['Is_Host_Team'] == True])
host_win_rate = (df[df['Is_Host_Team'] == True]['Result'] == 'Win').mean() * 100
non_host_win_rate = (df[df['Is_Host_Team'] == False]['Result'] == 'Win').mean() * 100

# Perform the hypothesis test
host_wins = (df[df['Is_Host_Team'] == True]['Result'] == 'Win').sum()
host_total = len(df[df['Is_Host_Team'] == True])
non_host_wins = (df[df['Is_Host_Team'] == False]['Result'] == 'Win').sum()
non_host_total = len(df[df['Is_Host_Team'] == False])
count = np.array([host_wins, non_host_wins])
nobs = np.array([host_total, non_host_total])
zstat, p_value = proportions_ztest(count, nobs, alternative='larger')

# Initialize the Dash app
app = Dash(__name__)
server = app.server

# Custom CSS styles
external_stylesheets = ['https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css']

app.layout = html.Div([
    # Header
    html.Div([
        html.Div([
            html.H1("FIFA World Cup Analysis", className="header-title"),
            html.P("Statistical Analysis of Home Advantage in World Cup Tournaments", 
                  className="header-subtitle")
        ], className="header-content")
    ], className="header"),
    
    # KPI Cards
    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    html.I(className="fas fa-futbol fa-2x"),
                    html.H3(f"{total_matches:,}", className="kpi-value"),
                    html.P("Total Matches", className="kpi-label")
                ], className="kpi-icon")
            ], className="kpi-card", style={'border-left': '4px solid #4CAF50'})
        ], className="kpi-column"),
        
        html.Div([
            html.Div([
                html.Div([
                    html.I(className="fas fa-trophy fa-2x"),
                    html.H3(f"{host_win_rate:.1f}%", className="kpi-value"),
                    html.P("Host Win Rate", className="kpi-label")
                ], className="kpi-icon")
            ], className="kpi-card", style={'border-left': '4px solid #2196F3'})
        ], className="kpi-column"),
        
        html.Div([
            html.Div([
                html.Div([
                    html.I(className="fas fa-chart-line fa-2x"),
                    html.H3(f"{non_host_win_rate:.1f}%", className="kpi-value"),
                    html.P("Non-Host Win Rate", className="kpi-label")
                ], className="kpi-icon")
            ], className="kpi-card", style={'border-left': '4px solid #FF9800'})
        ], className="kpi-column"),
        
        html.Div([
            html.Div([
                html.Div([
                    html.I(className="fas fa-flask fa-2x"),
                    html.H3(f"{p_value:.4f}", 
                           className="kpi-value", 
                           style={'color': 'green' if p_value < 0.05 else 'red'}),
                    html.P("Statistical Significance", className="kpi-label")
                ], className="kpi-icon")
            ], className="kpi-card", style={'border-left': '4px solid #9C27B0'})
        ], className="kpi-column")
    ], className="kpi-row"),
    
    # Filters Section
    html.Div([
        html.Div([
            html.H3("Filters", className="filter-title"),
            html.Div([
                html.Div([
                    html.Label("World Cup Year", className="filter-label"),
                    dcc.Dropdown(
                        id='year-selector',
                        options=[{'label': 'All Years', 'value': 'all'}] + 
                               [{'label': str(year), 'value': year} for year in sorted(df['Year'].unique())],
                        value='all',
                        clearable=False,
                        className="dropdown"
                    )
                ], className="filter-item"),
                
                html.Div([
                    html.Label("Team Type", className="filter-label"),
                    dcc.RadioItems(
                        id='team-type-selector',
                        options=[
                            {'label': ' All Teams', 'value': 'all'},
                            {'label': ' Host Teams', 'value': 'host'},
                            {'label': ' Non-Host Teams', 'value': 'non-host'}
                        ],
                        value='all',
                        inline=True,
                        className="radio-items"
                    )
                ], className="filter-item")
            ], className="filters-container")
        ], className="filters-card")
    ], className="filters-section"),
    
    # Charts Section
    html.Div([
        # Row 1
        html.Div([
            html.Div([
                dcc.Graph(id='win-rate-comparison', className="chart")
            ], className="chart-card")
        ], className="chart-row"),
        
        # Row 2
        html.Div([
            html.Div([
                dcc.Graph(id='goals-analysis', className="chart")
            ], className="chart-card", style={'flex': '1'}),
            
            html.Div([
                dcc.Graph(id='trend-analysis', className="chart")
            ], className="chart-card", style={'flex': '1'})
        ], className="chart-row", style={'gap': '20px'})
    ], className="charts-section"),
    
    # Conclusion Section
    html.Div([
        html.Div([
            html.H3("Analysis Conclusion", className="conclusion-title"),
            html.Div(id='conclusion-text', className="conclusion-content")
        ], className="conclusion-card")
    ], className="conclusion-section"),
    
    # Footer
    html.Div([
        html.P("© 2024 FIFA World Cup Analysis Dashboard | Built with Plotly Dash", 
              className="footer-text")
    ], className="footer")
], className="container")

# CSS Styles
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>FIFA World Cup Analysis Dashboard</title>
        {%favicon%}
        {%css%}
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                color: #333;
            }
            
            .container {
                max-width: 1400px;
                margin: 0 auto;
                padding: 20px;
            }
            
            /* Header */
            .header {
                background: rgba(255, 255, 255, 0.95);
                backdrop-filter: blur(10px);
                border-radius: 15px;
                padding: 30px;
                margin-bottom: 25px;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
            
            .header-title {
                font-size: 2.5rem;
                font-weight: 700;
                color: #2c3e50;
                margin-bottom: 10px;
                background: linear-gradient(135deg, #667eea, #764ba2);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            
            .header-subtitle {
                font-size: 1.1rem;
                color: #7f8c8d;
                font-weight: 400;
            }
            
            /* KPI Cards */
            .kpi-row {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 20px;
                margin-bottom: 25px;
            }
            
            .kpi-card {
                background: rgba(255, 255, 255, 0.95);
                backdrop-filter: blur(10px);
                padding: 25px;
                border-radius: 15px;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }
            
            .kpi-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
            }
            
            .kpi-icon {
                display: flex;
                align-items: center;
                gap: 15px;
            }
            
            .kpi-value {
                font-size: 2rem;
                font-weight: 700;
                color: #2c3e50;
                margin: 10px 0;
            }
            
            .kpi-label {
                font-size: 0.9rem;
                color: #7f8c8d;
                font-weight: 500;
            }
            
            /* Filters */
            .filters-section {
                margin-bottom: 25px;
            }
            
            .filters-card {
                background: rgba(255, 255, 255, 0.95);
                backdrop-filter: blur(10px);
                padding: 25px;
                border-radius: 15px;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
            
            .filter-title {
                font-size: 1.3rem;
                font-weight: 600;
                color: #2c3e50;
                margin-bottom: 20px;
            }
            
            .filters-container {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 20px;
            }
            
            .filter-item {
                margin-bottom: 15px;
            }
            
            .filter-label {
                display: block;
                font-weight: 600;
                color: #2c3e50;
                margin-bottom: 8px;
                font-size: 0.95rem;
            }
            
            .dropdown .Select-control {
                border-radius: 10px;
                border: 2px solid #e0e0e0;
                transition: border-color 0.3s ease;
            }
            
            .dropdown .Select-control:hover {
                border-color: #667eea;
            }
            
            .radio-items {
                display: flex;
                gap: 20px;
                margin-top: 5px;
            }
            
            /* Charts */
            .charts-section {
                margin-bottom: 25px;
            }
            
            .chart-row {
                display: flex;
                gap: 20px;
                margin-bottom: 20px;
            }
            
            .chart-card {
                background: rgba(255, 255, 255, 0.95);
                backdrop-filter: blur(10px);
                padding: 25px;
                border-radius: 15px;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
                flex: 1;
            }
            
            .chart {
                height: 400px;
            }
            
            /* Conclusion */
            .conclusion-section {
                margin-bottom: 25px;
            }
            
            .conclusion-card {
                background: rgba(255, 255, 255, 0.95);
                backdrop-filter: blur(10px);
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
            
            .conclusion-title {
                font-size: 1.3rem;
                font-weight: 600;
                color: #2c3e50;
                margin-bottom: 15px;
            }
            
            .conclusion-content {
                font-size: 1rem;
                line-height: 1.6;
                color: #555;
                background: linear-gradient(135deg, #f8f9fa, #e9ecef);
                padding: 20px;
                border-radius: 10px;
                border-left: 4px solid #667eea;
            }
            
            /* Footer */
            .footer {
                text-align: center;
                padding: 20px;
                color: rgba(255, 255, 255, 0.8);
                font-size: 0.9rem;
            }
            
            .footer-text {
                margin: 0;
            }
            
            /* Responsive Design */
            @media (max-width: 768px) {
                .container {
                    padding: 15px;
                }
                
                .header-title {
                    font-size: 2rem;
                }
                
                .kpi-row {
                    grid-template-columns: 1fr;
                }
                
                .chart-row {
                    flex-direction: column;
                }
                
                .filters-container {
                    grid-template-columns: 1fr;
                }
                
                .radio-items {
                    flex-direction: column;
                    gap: 10px;
                }
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

# Keep your existing callback function exactly as it was
@app.callback(
    [Output('win-rate-comparison', 'figure'),
     Output('goals-analysis', 'figure'),
     Output('trend-analysis', 'figure'),
     Output('conclusion-text', 'children')],
    [Input('year-selector', 'value'),
     Input('team-type-selector', 'value')]
)
def update_graphs(selected_year, selected_team_type):
    # Filter data based on selections
    filtered_df = df.copy()
    
    # Apply year filter
    if selected_year != 'all':
        filtered_df = filtered_df[filtered_df['Year'] == selected_year]
    
    # Apply team type filter
    if selected_team_type == 'host':
        filtered_df = filtered_df[filtered_df['Is_Host_Team'] == True]
    elif selected_team_type == 'non-host':
        filtered_df = filtered_df[filtered_df['Is_Host_Team'] == False]
    
    # Check if filtered data is empty
    if len(filtered_df) == 0:
        empty_fig = go.Figure()
        empty_fig.add_annotation(text="No data available for selected filters",
                               xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False)
        empty_fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        return empty_fig, empty_fig, empty_fig, "No data available for the selected filters."

    # 1. Win Rate Comparison Figure
    try:
        result_counts = filtered_df.groupby('Is_Host_Team')['Result'].value_counts(normalize=True).unstack().fillna(0) * 100
        result_counts = result_counts.reset_index().melt(id_vars='Is_Host_Team', value_name='Percentage', var_name='Result')
        fig1 = px.bar(result_counts, x='Is_Host_Team', y='Percentage', color='Result', barmode='group',
                     title='Match Outcome Distribution: Host vs Non-Host Teams',
                     labels={'Is_Host_Team': 'Is Host Team?', 'Percentage': 'Percentage (%)'},
                     color_discrete_map={'Win': '#4CAF50', 'Draw': '#FF9800', 'Loss': '#F44336'})
        fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    except:
        fig1 = go.Figure()
        fig1.add_annotation(text="Not enough data for comparison", xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False)
        fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')

    # 2. Goals Analysis Figure
    try:
        if filtered_df['Is_Host_Team'].nunique() > 1:
            fig2 = px.box(filtered_df, x='Is_Host_Team', y='Goals_For',
                         title='Goals Scored by Host vs Non-Host Teams',
                         labels={'Is_Host_Team': 'Is Host Team?', 'Goals_For': 'Goals Scored'},
                         color='Is_Host_Team')
            fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        else:
            team_type = "Host" if filtered_df['Is_Host_Team'].iloc[0] else "Non-Host"
            fig2 = px.histogram(filtered_df, x='Goals_For', 
                               title=f'Goals Scored by {team_type} Teams',
                               labels={'Goals_For': 'Goals Scored'})
            fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    except:
        fig2 = go.Figure()
        fig2.add_annotation(text="Not enough data for goals analysis", xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False)
        fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')

    # 3. Trend Analysis Figure
    if selected_year == 'all':
        try:
            trend_data = df.groupby(['Year', 'Is_Host_Team'])['Result'].apply(lambda x: (x == 'Win').mean() * 100).reset_index()
            fig3 = px.line(trend_data, x='Year', y='Result', color='Is_Host_Team',
                          title='Win Rate Over Time: Host vs Non-Host Teams',
                          labels={'Result': 'Win Rate (%)', 'Is_Host_Team': 'Is Host Team?'})
            fig3.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        except:
            fig3 = go.Figure()
            fig3.add_annotation(text="Error loading trend data", xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False)
            fig3.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    else:
        fig3 = go.Figure()
        fig3.add_annotation(text="Select 'All Years' to see trend analysis",
                           xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False)
        fig3.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')

    # Update conclusion text
    try:
        if selected_year == 'all':
            conclusion = f"""
            Based on historical data from all FIFA World Cups, our analysis {'rejects' if p_value < 0.05 else 'fails to reject'} the null hypothesis (p-value: {p_value:.4f}).
            Host teams have a win rate of {host_win_rate:.1f}%, compared to {non_host_win_rate:.1f}% for non-host teams.
            This {'supports' if p_value < 0.05 else 'does not support'} the theory of a home advantage in World Cup tournaments.
            """
        else:
            year_data = df[df['Year'] == selected_year]
            if len(year_data) > 0:
                host_country = year_data['Host_Country'].iloc[0] if 'Host_Country' in year_data.columns else "Unknown"
                host_wins = len(year_data[(year_data['Is_Host_Team'] == True) & (year_data['Result'] == 'Win')])
                host_matches = len(year_data[year_data['Is_Host_Team'] == True])
                host_rate = (host_wins / host_matches * 100) if host_matches > 0 else 0
                
                conclusion = f"Analysis for the {selected_year} World Cup (Host: {host_country}). Host team win rate: {host_rate:.1f}% ({host_wins}/{host_matches} wins)."
            else:
                conclusion = f"No detailed data available for {selected_year} World Cup."
    except:
        conclusion = "Error generating conclusion text."

    return fig1, fig2, fig3, conclusion

# Run the app
if __name__ == '__main__':
    app.run(debug=True)