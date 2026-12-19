**Generational Analysis of Gender & Social Attitudes**


An exploratory data analysis and statistical hypothesis testing project examining how attitudes toward masculinity, dating norms, societal pressure, and consent differ across male age cohorts (18–34, 35–64, and 65+).

**Tech stack:** Python, Pandas, SciPy, Matplotlib, Jupyter

**Methodology**

**1. Data Hygiene & Preprocessing (src/data_cleaning.py):**
* Filtered missing age groups and implemented chronological ordering — 18 - 34 -> 35 - 64 -> 65 and up.
* Converted 'No answer' entries into missing values to preserve test integrity.
* Parsed survey fields (q0020_0002) into clean binary indicators (Yes/No).


**2. Statistical Hypothesis Testing (scipy.stats):**
* Constructed normalized row-percentage cross-tabulations (pd.crosstab) across age groups.
* Conducted Chi-Square tests of independence (chi2_contingency) at a 0.05 significance level to evaluate whether generational differences were statistically significant.

**Main findings:**
* Explicit Consent Adoption: Chi-Square test(p = 4.29 × 10⁻¹²) means that younger men are twice more likely to ask for consent as compared to men aged 65+ years.
* Shift Away from Traditional Provider Norms: Only 31.3% of men aged 18–34 report always trying to pay on dates as compared to over half of men in older cohorts (52.6% for 35–64 and 51.6% for 65+), suggesting the effects of traditional gender roles. 
* Heightened Awareness of Social Pressure: Over three-quarters of 18–34 respondents feel society puts unhealthy pressure on men, declining steadily across older generations (60.3% and 55.1%).
* Responsiveness to Cultural Movements: Nearly 1 in 5 men aged 18–34 (19.7%) reported changing their romantic behavior following the #MeToo movement, nearly triple the rate among men aged 65+ (6.8%).


**Broader Context: Women in the Workforce & Evolving Social Norms**
These generational shifts correspond with  changes in modern society, specifically the  increase in female labor force participation, financial independence, and representation in professional office spaces:

* Economic Parity & Dating Dynamics: The traditional expectation of men as sole providers has weakened as a result of women gaining greater financial autonomy and presence in corporate environment. This led to the sharp drop in 18–34 men feeling obligated to always pay on dates.
* Workplace Accountability & Boundary Awareness: Increased gender integration in corporate workspaces, workplace ethics and cultural movements like #MeToo have helped reshape the way the younger generation views interpersonal boundaries, leading to a higher adoption of explicit verbal consent(51.9%) and greater behavioral adaptability(19.7%).
* Redefining Masculinity Amid Structural Change:  As traditional male-dominated roles in both workplaces and homes evolve, a large number of younger men(76.5%) reported having experienced conflicting societal expectations surrounding masculinity.
