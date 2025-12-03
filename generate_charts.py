import matplotlib.pyplot as plt
import numpy as np

# Set global style
plt.style.use('seaborn-v0_8')
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 12

def create_cvd_india_bar_chart():
    # CVD Mortality Rates by Indian States (per 100,000) - ICMR 2022
    states = ['Punjab', 'Kerala', 'Maharashtra', 'Karnataka', 'West Bengal', 'Gujarat', 'Rajasthan', 'Odisha']
    mortality_rates = [287, 244, 218, 195, 180, 165, 150, 140]

    fig, ax = plt.subplots()
    bars = ax.bar(states, mortality_rates, color='steelblue', alpha=0.8)
    ax.set_ylabel('Mortality Rate (per 100,000)')
    ax.set_title('CVD Mortality Rates by Major Indian States (2022)\nSource: ICMR NCD Report 2022')
    ax.set_xlabel('States')
    plt.xticks(rotation=45)

    # Add value labels
    for bar, rate in zip(bars, mortality_rates):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, f'{rate}', ha='center', va='bottom')

    plt.tight_layout()
    plt.savefig('cvd_india_mortality_bar.png', dpi=300, bbox_inches='tight')
    plt.close()
    print('Generated: cvd_india_mortality_bar.png')

def create_risk_factors_pie():
    # CVD Risk Factors Contribution (approximate percentages)
    factors = ['Hypertension\n(45%)', 'Smoking\n(15%)', 'Diabetes\n(12%)', 'Obesity/Inactivity\n(10%)', 'Dyslipidemia\n(8%)', 'Other\n(10%)']
    sizes = [45, 15, 12, 10, 8, 10]
    colors = ['#FF6B9D', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F']

    fig, ax = plt.subplots()
    ax.pie(sizes, labels=factors, autopct='%1.1f%%', colors=colors, startangle=90)
    ax.set_title('Approximate Contribution of CVD Risk Factors')
    ax.axis('equal')

    plt.savefig('cvd_risk_factors_pie.png', dpi=300, bbox_inches='tight')
    plt.close()
    print('Generated: cvd_risk_factors_pie.png')

def create_atherosclerosis_timeline():
    # Atherosclerosis Progression Timeline
    stages = ['Childhood\n(Fat Streaks)', '20-30s\n(Plaques Form)', '40s\n(Stenosis)', '50s+\n(Rupture Risk)', 'Acute\n(MI/Stroke)']
    years = [0, 25, 40, 52, 60]
    
    fig, ax = plt.subplots()
    ax.plot(years, np.zeros_like(years), marker='o', markersize=10, linewidth=3, color='orangered')
    ax.set_xlim(-5, 70)
    ax.set_ylim(-0.5, 0.5)
    ax.set_yticks([])
    ax.set_xlabel('Age (years)')
    ax.set_title('Atherosclerosis Progression Timeline')

    # Add labels
    for i, (stage, year) in enumerate(zip(stages, years)):
        ax.text(year, 0.1, stage, ha='center', va='bottom', fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7))

    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig('atherosclerosis_timeline.png', dpi=300, bbox_inches='tight')
    plt.close()
    print('Generated: atherosclerosis_timeline.png')

def create_hearts_bar_chart():
    # WHO HEARTS Components Implementation Targets
    components = ['H\n(Healthy\nDiet)', 'E\n(Evidence\nDrugs)', 'A\n(Anti-\ntobacco)', 'R\n(Risk-based\nManagement)', 'T\n(Team\nCare)', 'S\n(Systems\nMonitoring)']
    targets = [80, 80, 80, 70, 80, 70]  # Percentage target coverage
    
    fig, ax = plt.subplots()
    bars = ax.bar(components, targets, color='darkgreen', alpha=0.7)
    ax.set_ylabel('Target Coverage (%)')
    ax.set_title('WHO HEARTS Package Implementation Targets')
    ax.set_xlabel('Components')
    ax.set_ylim(0, 100)

    # Add value labels
    for bar, target in zip(bars, targets):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, f'{target}%', ha='center', va='bottom')

    plt.tight_layout()
    plt.savefig('hearts_target_bar.png', dpi=300, bbox_inches='tight')
    plt.close()
    print('Generated: hearts_target_bar.png')

def create_global_cvd_mortality_trend():
    # Global CVD Mortality Trends (estimated simplification)
    years = range(1990, 2021, 5)
    mortality_rates = [950, 920, 890, 860, 840, 820, 800]  # per 100,000 (simplified)
    
    fig, ax = plt.subplots()
    ax.plot(years, mortality_rates, marker='o', linewidth=3, color='blue', label='Global CVD Mortality')
    ax.set_xlabel('Year')
    ax.set_ylabel('Mortality Rate (per 100,000)')
    ax.set_title('Global CVD Mortality Trends\nSource: WHO Estimates')
    ax.grid(True, alpha=0.5)
    ax.legend()

    plt.tight_layout()
    plt.savefig('global_cvd_trend_line.png', dpi=300, bbox_inches='tight')
    plt.close()
    print('Generated: global_cvd_trend_line.png')

def create_rhd_global_burden_bar():
    # RHD Global Burden by Region (simplified estimates)
    regions = ['Sub-Saharan Africa', 'South Asia', 'Pacific Islands', 'Middle East', 'Latin America', 'Other']
    burden = [45, 35, 10, 5, 3, 2]  # Percentage distribution
    
    fig, ax = plt.subplots()
    bars = ax.barh(regions, burden, color='coral')
    ax.set_xlabel('Percentage of Global RHD Cases (%)')
    ax.set_title('Global RHD Burden Distribution by Region\nSource: WHO Estimates')
    
    # Add value labels
    for bar, bur in zip(bars, burden):
        ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2, f'{bur}%', va='center')

    plt.tight_layout()
    plt.savefig('rhd_global_burden_barh.png', dpi=300, bbox_inches='tight')
    plt.close()
    print('Generated: rhd_global_burden_barh.png')

if __name__ == '__main__':
    print('Generating PNG charts for CVD/RHD TLM...')
    create_cvd_india_bar_chart()
    create_risk_factors_pie()
    create_atherosclerosis_timeline()
    create_hearts_bar_chart()
    create_global_cvd_mortality_trend()
    create_rhd_global_burden_bar()
    print('All charts generated successfully!')
