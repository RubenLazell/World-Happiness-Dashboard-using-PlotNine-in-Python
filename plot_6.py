import pandas as pd
from plotnine import *

# === Read and prepare data ===
df = pd.read_csv("happiness_data/2024.csv")

df = df.rename(columns={
    'Country name': 'Country',
    'Happiness score': 'Happiness_Score',
    'Economy (GDP per Capita)\t': 'GDP_per_Capita'
}).dropna(subset=[
    'Happiness_Score', 'GDP_per_Capita', 'Freedom to make life choices'
])

# === Plot ===
p = (
    ggplot(df, aes(x='GDP_per_Capita', y='Freedom to make life choices', color='Happiness_Score'))
    + geom_point(size=3, alpha=0.9)
    + scale_color_gradient2(
        low='#d73027',     # vivid red (low happiness)
        mid='#fee08b',     # bright yellow (mid happiness)
        high='#1a9850',    # deep green-blue (high happiness)
        midpoint=5.5       # roughly the global average
    )
    + labs(
        title='Happiness Requires Both Wealth and Freedom',
        subtitle='Countries with both high income and strong personal freedom report the highest happiness scores (2024)',
        x='GDP per Capita (log-scaled contribution)',
        y='Freedom to Make Life Choices (survey score)',
        color='Happiness Score (0–10)',
        caption='Source: World Happiness Report 2024'
    )
    + theme_bw()
    + theme(
        legend_position='right',
        plot_title=element_text(weight='bold', size=12),
        plot_subtitle=element_text(size=10),
        axis_text=element_text(size=9),
        legend_text=element_text(size=8),
        legend_title=element_text(weight='bold', size=9)
    )
)

# === Save ===
p.save("happiness_wealth_freedom_2024.png", dpi=300, width=8, height=6)
print("✅ Saved: happiness_wealth_freedom_2024.png")
