import pandas as pd
from plotnine import *

# Read data
df = pd.read_csv("happiness_data/2024.csv")

df = df.rename(columns={
    'Country name': 'Country',
    'Happiness score': 'Happiness_Score',
    'Economy (GDP per Capita)\t': 'GDP_per_Capita'
}).dropna(subset=[
    'Happiness_Score', 'GDP_per_Capita', 'Social support'
])

# Plot
p = (
    ggplot(df, aes(x='GDP_per_Capita', y='Social support', color='Happiness_Score'))
    + geom_point(size=3, alpha=0.9)
    + scale_color_gradient2(
        low='#d73027',     # vivid red (low happiness)
        mid='#fee08b',     # bright yellow (mid happiness)
        high='#1a9850',    # deep green-blue (high happiness)
        midpoint=5.5       # roughly the global average
    )
    + labs(
        title='Happiness Thrives Where Wealth and Social Support Coexist',
        subtitle='Across all nations, happiness peaks when prosperity meets strong social networks,\n'
                 'and among the wealthy, social support explains most differences in well-being',
        x='GDP per Capita (log-scaled contribution)',
        y='Social Support (survey score)',
        color='Happiness Score (0–10)',
        caption='Source: World Happiness Report 2024'
    )
    + theme_bw()
    + theme(
        panel_background=element_rect(fill='#FFF9D7', color=None),
        plot_background=element_rect(fill='#FFF9D7', color=None),
        legend_background=element_rect(fill='#FFF9D7', color=None),
        legend_box_background=element_rect(fill='#FFF9D7', color=None),

        legend_position='right',
        plot_title=element_text(weight='bold', size=12),
        plot_subtitle=element_text(size=10),
        axis_text=element_text(size=9, color='black'),
        legend_text=element_text(size=8),
        legend_title=element_text(weight='bold', size=9),
        panel_grid_major=element_line(color='#dddddd', size=0.3),
        panel_grid_minor=element_blank()
    )
)

# Save
p.save("happiness_wealth_socialsupport_2024.png", dpi=300, width=8, height=6)
