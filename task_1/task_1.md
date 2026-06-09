**Data**
Countries exhibit different data completeness levels, which affects estimation reliability. Missing observations within the observed period were linearly interpolated where possible. Boundary observations (e.g., CHE 2016) and future observations (2024–2025) were estimated using country-specific linear trend extrapolation based on available observations. 
The United Kingdom, OECD data were only available for 2016–2017. Subsequent observations were estimated using the same extrapolation procedure applied elsewhere, but these estimates should be interpreted with caution due to the limited number of observed data points

**Graph**
'researchers.png' - Solid lines represent observed/interpolated OECD values, while dashed lines indicate extrapolated estimates for 2024–2025.

**Key Trends**
 - CAN:
    Canada is experiencing aggressive, almost perfectly linear upward momentum. Between 2016 and 2023, the data grew by roughly 48%.
 - CHE:
    Switzerland shows highly predictable growth. It increased by about 26.6% from 2016 to 2023.
 - ZAF:
    South Africa peaked early in 2017 (at 29,515) and has since been locked in a slow, multi-year contraction. By 2022, it had dropped entirely below its original 2016 baseline. Because of this persistent post-2017 slump, the model projects the decline to continue into 2024 and 2025
 - GBR:
    UK estimates are associated with substantially greater uncertainty than those for the other countries because of the limited availability of observed data.

**Code**
Different estimation methods were applied depending on the pattern of missing data. For Switzerland, missing observations occurred between known values and were therefore estimated using linear interpolation. For Canada and South Africa, observations were available through 2023, so only the missing 2024–2025 values required extrapolation. For the United Kingdom, the absence of observations after 2017 meant that interpolation was not possible, and a linear trend fitted to the available observations was used to extrapolate subsequent years

**Additional Analyses**
- 'growth_rate.png' Canada shows the strongest growth in researcher capacity over the period, while Switzerland exhibits steady moderate expansion. The United Kingdom shows minimal growth, although this is partly driven by the extrapolation method used due to missing data. South Africa shows stagnation with slight negative growth on average.

We could also measure how stable researcher numbers are, compare countries, check correlation between countries