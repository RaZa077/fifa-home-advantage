import numpy as np
from statsmodels.stats.proportion import proportions_ztest

def perform_hypothesis_test(df):
    """Perform two-proportion z-test for home advantage"""
    host_stats = df[df['Is_Host_Team'] == True]
    non_host_stats = df[df['Is_Host_Team'] == False]

    host_wins = (host_stats['Result'] == 'Win').sum()
    non_host_wins = (non_host_stats['Result'] == 'Win').sum()
    host_total = len(host_stats)
    non_host_total = len(non_host_stats)

    count = np.array([host_wins, non_host_wins])
    nobs = np.array([host_total, non_host_total])
    
    zstat, p_value = proportions_ztest(count, nobs, alternative='larger')
    
    return {
        'zstat': zstat,
        'p_value': p_value,
        'host_win_rate': host_wins/host_total*100,
        'non_host_win_rate': non_host_wins/non_host_total*100,
        'host_wins': host_wins,
        'host_total': host_total,
        'non_host_wins': non_host_wins,
        'non_host_total': non_host_total
    }