import pandas as pd

def load_and_clean_data():
    """Load and clean the World Cup data"""
    matches_df = pd.read_csv('../data/raw/WorldCupMatches.csv')
    cups_df = pd.read_csv('../data/raw/WorldCups.csv')
    
    # Create host country mapping
    host_dict = cups_df.set_index('Year')['Country'].to_dict()
    matches_df['Host_Country'] = matches_df['Year'].map(host_dict)
    
    # Clean team names
    matches_df['Home Team Name'] = matches_df['Home Team Name'].str.replace('rn">', '').str.replace('&amp;', 'and').str.strip()
    matches_df['Away Team Name'] = matches_df['Away Team Name'].str.replace('rn">', '').str.replace('&amp;', 'and').str.strip()
    matches_df['Host_Country'] = matches_df['Host_Country'].str.replace('&amp;', 'and').str.strip()
    
    return matches_df, cups_df

def create_team_centric_data(matches_df):
    """Create team-centric view of match data"""
    # Home team perspective
    home_team_df = matches_df[['Year', 'Home Team Name', 'Home Team Goals', 'Away Team Goals', 'Home_Is_Host']].copy()
    home_team_df = home_team_df.rename(columns={
        'Home Team Name': 'Team', 'Home Team Goals': 'Goals_For', 
        'Away Team Goals': 'Goals_Against', 'Home_Is_Host': 'Is_Host_Team'
    })
    home_team_df['Is_Home_Match'] = True

    # Away team perspective
    away_team_df = matches_df[['Year', 'Away Team Name', 'Away Team Goals', 'Home Team Goals', 'Away_Is_Host']].copy()
    away_team_df = away_team_df.rename(columns={
        'Away Team Name': 'Team', 'Away Team Goals': 'Goals_For', 
        'Home Team Goals': 'Goals_Against', 'Away_Is_Host': 'Is_Host_Team'
    })
    away_team_df['Is_Home_Match'] = False

    # Combine both
    team_performance_df = pd.concat([home_team_df, away_team_df], ignore_index=True)
    team_performance_df['Goal_Difference'] = team_performance_df['Goals_For'] - team_performance_df['Goals_Against']
    team_performance_df['Result'] = team_performance_df['Goal_Difference'].apply(lambda x: 'Win' if x > 0 else 'Draw' if x == 0 else 'Loss')
    
    return team_performance_df