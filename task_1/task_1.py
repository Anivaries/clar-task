import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px


pd_csv = pd.read_csv(r'task_1\task_1_data.csv')

df_clean = pd_csv.pivot(index='TIME_PERIOD',
                        columns='REF_AREA', values='OBS_VALUE')

df_clean['CHE'] = df_clean['CHE'].interpolate(method='linear')

df_c = df_clean.reindex(range(2016, 2026))

df_clean = df_c.copy()
for col in ['CAN', 'CHE', 'ZAF', 'GBR']:
    known = df_clean[col].dropna()
    trend = np.polynomial.Polynomial.fit(known.index, known.values, deg=1)
    print(trend.convert())

    df_clean[col] = df_clean[col].fillna(
        pd.Series(trend(df_c.index), index=df_c.index))
print(df_clean.round(2))
# # Compound Annual Growth Rate
# start_year = 2016
# end_year = 2025
# n_years = end_year - start_year

# cagr = (df_clean.loc[end_year] / df_clean.loc[start_year]) ** (1 / n_years) - 1

# cagr = (cagr * 100).round(2)
# print(cagr)
# #!CAGR


# # Growth rate
# growth_rate = df_clean.pct_change() * 100
# growth_rate = growth_rate.round(2)

# print(growth_rate)
# #!Growth rate

# # Generate chart
fig = go.Figure()

countries = ['CAN', 'CHE', 'GBR', 'ZAF']

for country in countries:

    fig.add_trace(
        go.Scatter(
            x=df_clean.loc[2016:2023].index,
            y=df_clean.loc[2016:2023, country],
            mode='lines+markers',
            name=country
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df_clean.loc[2023:2025].index,
            y=df_clean.loc[2023:2025, country],
            mode='lines+markers',
            line=dict(dash='dash'),
            showlegend=False,
            hovertemplate=(
                f'{country}<br>'
                'Year: %{x}<br>'
                'Researchers: %{y:,.0f}'
                '<br><b>Estimated</b>'
                '<extra></extra>'
            )
        )
    )

fig.update_layout(
    title='OECD Researchers (FTE), 2016–2025',
    xaxis_title='Year',
    yaxis_title='Researchers (FTE)',
    template='plotly_white',
    hovermode='x unified'
)

fig.show()
