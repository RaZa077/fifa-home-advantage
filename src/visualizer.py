import plotly.express as px
import plotly.graph_objects as go

def create_win_rate_chart(df):
    """Create win rate comparison chart"""
    result_counts = df.groupby('Is_Host_Team')['Result'].value_counts(normalize=True).unstack().fillna(0) * 100
    result_counts = result_counts.reset_index().melt(id_vars='Is_Host_Team', value_name='Percentage', var_name='Result')
    
    fig = px.bar(result_counts, x='Is_Host_Team', y='Percentage', color='Result', barmode='group',
                 title='Match Outcome Distribution: Host vs Non-Host Teams',
                 labels={'Is_Host_Team': 'Is Host Team?', 'Percentage': 'Percentage (%)'},
                 color_discrete_map={'Win': '#4CAF50', 'Draw': '#FF9800', 'Loss': '#F44336'})
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    
    return fig

def create_goals_chart(df):
    """Create goals analysis chart"""
    fig = px.box(df, x='Is_Host_Team', y='Goals_For', color='Is_Host_Team',
                 title='Goals Scored by Host vs Non-Host Teams',
                 labels={'Is_Host_Team': 'Is Host Team?', 'Goals_For': 'Goals Scored'})
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    
    return fig

def create_trend_chart(df):
    """Create trend analysis chart"""
    trend_data = df.groupby(['Year', 'Is_Host_Team'])['Result'].apply(lambda x: (x == 'Win').mean() * 100).reset_index()
    fig = px.line(trend_data, x='Year', y='Result', color='Is_Host_Team',
                  title='Win Rate Over Time: Host vs Non-Host Teams',
                  labels={'Result': 'Win Rate (%)', 'Is_Host_Team': 'Is Host Team?'})
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    
    return fig