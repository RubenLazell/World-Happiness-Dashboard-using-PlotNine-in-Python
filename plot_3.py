import pandas as pd
from plotnine import *
import numpy as np

# Read data
df = pd.read_csv("happiness_data/2024.csv")

df = df.rename(columns={
    'Country name': 'Country',
    'Happiness score': 'Happiness_Score',
    'Economy (GDP per Capita)\t': 'GDP_per_Capita'
}).dropna(subset=['Happiness_Score', 'GDP_per_Capita'])

# Fit simple linear regression
coef = np.polyfit(df['GDP_per_Capita'], df['Happiness_Score'], 1)
predicted = np.polyval(coef, df['GDP_per_Capita'])
df['Residual'] = df['Happiness_Score'] - predicted

# Get top 10 overperformers and underperformers
top10 = df.nlargest(10, 'Residual')
bottom10 = df.nsmallest(10, 'Residual')

# Combine for plotting
residuals_df = pd.concat([top10, bottom10])
residuals_df['Performance'] = np.where(
    residuals_df['Residual'] > 0, 'Above Expected', 'Below Expected'
)

# Plot
p = (
    ggplot(residuals_df, aes(x='reorder(Country, Residual)', y='Residual', fill='Performance'))
    + geom_col(show_legend=False)
    + coord_flip()
    + geom_hline(yintercept=0, color='black')
    + scale_fill_manual(values={'Above Expected': 'seagreen', 'Below Expected': 'indianred'})
    + labs(
        title='Who Is Happier (or Sadder) Than Their GDP Suggests?',
        subtitle='Some nations report different happiness levels than GDP predicts',
        x='',
        y='Difference from Predicted Happiness (Residual)',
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

# Save plot
p.save("happiness_residuals_vs_gdp_2024.png", dpi=300, width=8, height=6)
