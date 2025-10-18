import pandas as pd
from plotnine import *

# Read and prepare data
df = pd.read_csv("happiness_data/2024.csv")

# Clean and rename
df = df.rename(columns={
    'Country name': 'Country',
    'Happiness score': 'Happiness_Score',
    'Economy (GDP per Capita)\t': 'GDP_per_Capita',
    'Freedom to make life choices': 'Freedom'
}).dropna(subset=[
    'Happiness_Score', 'GDP_per_Capita',
    'Social support', 'Healthy life expectancy',
    'Freedom', 'Generosity', 'Perceptions of corruption'
])

# Filter only the 6 countries from previous
selected = df[df['Country'].isin([
    'Venezuela', 'Mozambique', 'Nicaragua',  # happier than expected
    'Lebanon', 'Botswana', 'Afghanistan'     # sadder than expected
])].copy()

# Group labels
selected['Group'] = selected['Country'].apply(
    lambda x: 'Happier than expected' if x in ['Venezuela', 'Mozambique', 'Nicaragua']
    else 'Sadder than expected'
)

# Relevant factors
factors = [
    'GDP_per_Capita', 'Social support', 'Healthy life expectancy',
    'Freedom', 'Generosity', 'Perceptions of corruption'
]

# Long format
compare = selected.melt(
    id_vars=['Country', 'Group'],
    value_vars=factors,
    var_name='Factor',
    value_name='Score'
)

# Plot
p = (
    ggplot(compare, aes(x='Factor', y='Score', fill='Group'))
    + geom_col(position='dodge')
    + scale_fill_manual(values={
        'Happier than expected': 'seagreen',
        'Sadder than expected': 'indianred'
    })
    + labs(
        title='How Do the Outlier Countries Differ?',
        subtitle='Countries happier than expected report stronger social support and freedom',
        x='',
        y='Average Indicator Score (0–2 scale)',
        caption='Source: World Happiness Report 2024'
    )
    + theme_bw()
    + theme(
        panel_background=element_rect(fill='#FFF9D7', color=None),
        plot_background=element_rect(fill='#FFF9D7', color=None),
        legend_background=element_rect(fill='#FFF9D7', color=None),
        legend_box_background=element_rect(fill='#FFF9D7', color=None),
        axis_text_x=element_text(rotation=30, ha='right'),
        legend_title=element_blank(),
        plot_title=element_text(weight='bold', size=12),
        plot_subtitle=element_text(size=10),
        axis_text=element_text(size=9),
        legend_text=element_text(size=8),
        legend_position='right',
        panel_grid_major=element_line(color='#dddddd', size=0.3),
        panel_grid_minor=element_blank()
    )
)

# Save
p.save("top3_bottom3_manual_factors_2024.png", dpi=300, width=8, height=6)
