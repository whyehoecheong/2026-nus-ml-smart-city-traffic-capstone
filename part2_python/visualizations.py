import matplotlib.pyplot as plt
import seaborn as sns
import os
import logging

# Configure module-level logger
logger = logging.getLogger(__name__)

def generate_and_save_plots(df):
    """
    Generates three informative Matplotlib/Seaborn plots and saves them with logging verification.
    """
    sns.set_theme(style="whitegrid")
    os.makedirs('plots', exist_ok=True)

    # 1. Figure 1: Weekday vs. Weekend Hourly Traffic Demand
    plt.figure(figsize=(10, 5))
    hourly_trend = df.groupby(['hour', 'is_weekend'])['traffic_volume'].mean().reset_index()
    sns.lineplot(
        data=hourly_trend,
        x='hour',
        y='traffic_volume',
        hue='is_weekend',
        palette='tab10',
        marker='o'
    )
    plt.title('Average Traffic Volume by Hour (Weekday vs. Weekend)')
    plt.xlabel('Hour of Day')
    plt.ylabel('Average Traffic Volume')
    plt.legend(title='Is Weekend', labels=['Weekday', 'Weekend'])
    plt.xticks(range(0, 24))

    fig1_path = 'plots/traffic_by_hour_weekend.png'
    plt.savefig(fig1_path, bbox_inches='tight')
    plt.close()
    logger.info(f"Successfully saved Figure 1 to: {fig1_path}")

    # 2. Figure 2: Temperature vs. Traffic Volume
    plt.figure(figsize=(10, 5))
    sns.scatterplot(
        data=df.sample(n=min(1000, len(df)), random_state=42),
        x='temp',
        y='traffic_volume',
        hue='congestion_category',
        palette='viridis',
        alpha=0.6
    )
    plt.title('Temperature (K) vs. Traffic Volume (Sampled Data)')
    plt.xlabel('Temperature (Kelvin)')
    plt.ylabel('Traffic Volume')
    plt.legend(title='Congestion Category')

    fig2_path = 'plots/temp_vs_traffic.png'
    plt.savefig(fig2_path, bbox_inches='tight')
    plt.close()
    logger.info(f"Successfully saved Figure 2 to: {fig2_path}")

    # 3. Figure 3: Distribution of Traffic Congestion Categories
    plt.figure(figsize=(8, 5))
    order = ['Low', 'Medium-Low', 'Medium-High', 'High']
    sns.countplot(
        data=df,
        x='congestion_category',
        order=order,
        palette='coolwarm',
        hue='congestion_category',
        legend=False
    )
    plt.title('Distribution of Traffic Congestion Categories')
    plt.xlabel('Congestion Category')
    plt.ylabel('Count')

    fig3_path = 'plots/congestion_distribution.png'
    plt.savefig(fig3_path, bbox_inches='tight')
    plt.close()
    logger.info(f"Successfully saved Figure 3 to: {fig3_path}")
