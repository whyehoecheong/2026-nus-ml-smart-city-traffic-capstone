import matplotlib.pyplot as plt
import seaborn as sns
import os
import logging

# Configure module-level logger
logger = logging.getLogger(__name__)

def generate_and_save_plots(df):
    """
    Generates and saves informative Matplotlib/Seaborn plots with clear logging verification.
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

    # 2. Figure 2: Temperature vs. Traffic Volume with Congestion Tiers
    plt.figure(figsize=(10, 5))
    sns.scatterplot(
        data=df.sample(n=min(1000, len(df)), random_state=42),
        x='temp',
        y='traffic_volume',
        hue='quartile_congestion_tier',
        palette='viridis',
        alpha=0.6
    )
    plt.title('Temperature (K) vs. Traffic Volume (Sampled Data)')
    plt.xlabel('Temperature (Kelvin)')
    plt.ylabel('Traffic Volume')
    plt.legend(title='Quartile Congestion Tier')

    fig2_path = 'plots/temp_vs_traffic.png'
    plt.savefig(fig2_path, bbox_inches='tight')
    plt.close()
    logger.info(f"Successfully saved Figure 2 to: {fig2_path}")

    # 3. Figure 3: Distribution of Traffic Congestion Categories
    plt.figure(figsize=(8, 5))
    order = ['Quartile-Low', 'Quartile-Medium-Low', 'Quartile-Medium-High', 'Quartile-High']
    sns.countplot(
        data=df,
        x='quartile_congestion_tier',
        order=order,
        palette='coolwarm',
        hue='quartile_congestion_tier',
        legend=False
    )
    plt.title('Distribution of Traffic Congestion Categories')
    plt.xlabel('Quartile Congestion Tier')
    plt.ylabel('Count')

    fig3_path = 'plots/congestion_distribution.png'
    plt.savefig(fig3_path, bbox_inches='tight')
    plt.close()
    logger.info(f"Successfully saved Figure 3 to: {fig3_path}")

    # 4. Figure 4: Weather Conditions vs. Traffic Volume
    if 'weather_main' in df.columns:
        plt.figure(figsize=(12, 6))
        sns.boxplot(
            data=df,
            x='weather_main',
            y='traffic_volume',
            palette='Set2',
            hue='weather_main',
            legend=False
        )
        plt.title('Traffic Volume Distribution across Weather Conditions')
        plt.xlabel('Weather Condition')
        plt.ylabel('Traffic Volume')
        plt.xticks(rotation=45)

        fig4_path = 'plots/weather_vs_traffic.png'
        plt.savefig(fig4_path, bbox_inches='tight')
        plt.close()
        logger.info(f"Successfully saved Figure 4 to: {fig4_path}")
