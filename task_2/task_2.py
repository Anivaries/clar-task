from collections import Counter

import pandas as pd
import plotly.express as px
import re
import requests

all_keywords = []


def normalize_keyword(keyword):
    keyword = keyword.lower().strip()
    keyword = re.sub(r'[‐-–—]', '-', keyword)
    keyword = ' '.join(keyword.split())

    return keyword


for page in range(1, 11):
    response = requests.get(
        'https://doaj.org/api/search/articles/covid',
        params={'page': page, 'pageSize': 100}
    )

    data = response.json()

    for article in data['results']:
        keywords = article['bibjson'].get('keywords', [])
        all_keywords.extend([normalize_keyword(k)
                            for k in (keywords)])
counter = Counter(all_keywords)
top20 = counter.most_common(20)
print(top20)


# Generate chart
# keywords = [item[0] for item in top20]
# counts = [item[1] for item in top20]

# df = pd.DataFrame({'Keyword': keywords, 'Count': counts})

# df = df.sort_values(by='Count', ascending=True)


# fig = px.bar(
#     df,
#     x='Count',
#     y='Keyword',
#     orientation='h',
#     text_auto=True,
#     title='Top 20 Keywords in 'Covid' Articles (Top 1000)',
#     color='Count',
#     color_continuous_scale='Blues'
# )

# fig.update_layout(
#     xaxis_title='Occurrence Count',
#     yaxis_title='Keywords',
#     title_font_size=18,
#     coloraxis_showscale=False,
#     template='plotly_white',
#     width=900,
#     height=600,
#     margin=dict(l=150, r=50, t=50, b=50)
# )

# fig.update_traces(textposition='outside')
# fig.show()
