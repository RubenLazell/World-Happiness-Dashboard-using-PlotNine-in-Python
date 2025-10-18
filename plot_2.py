import pandas as pd
from plotnine import *

# Read data
df = pd.read_csv("happiness_data/2024.csv")

# Clean and rename
df = df.rename(columns={
    'Country name': 'Country',
    'Happiness score': 'Happiness_Score',
    'Economy (GDP per Capita)\t': 'GDP_per_Capita'
}).dropna(subset=['Happiness_Score', 'GDP_per_Capita'])

# Plot GDP per Capita vs Happiness
p = (
    ggplot(df, aes(x='GDP_per_Capita', y='Happiness_Score'))
    + geom_point(alpha=0.6, color='steelblue')
    + geom_smooth(method='lm', color='black', se=False)
    + labs(
        title='Richer Countries Tend to Be Happier',
        subtitle='Happiness generally rises with wealth, but money alone does not capture the whole picture',
        x='GDP per Capita (contribution score)',
        y='Happiness Score (0–10)',
        caption='Source: World Happiness Report 2024'
    )
    + theme_bw()
    + theme(
        panel_background=element_rect(fill='#FFF9D7', color=None),
        plot_background=element_rect(fill='#FFF9D7', color=None),
        legend_background=element_rect(fill='#FFF9D7', color=None),
        legend_box_background=element_rect(fill='#FFF9D7', color=None),
        plot_title=element_text(weight='bold', size=12),
        plot_subtitle=element_text(size=10),
        axis_text=element_text(size=9),
        axis_title=element_text(size=9),
        panel_grid_major=element_line(color='#dddddd', size=0.3),
        panel_grid_minor=element_blank()
    )
)

# Save
p.save("gdp_vs_happiness_2024.png", dpi=300, width=8, height=6)
