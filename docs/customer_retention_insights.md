
# Customer Cohort Retention Analysis

## 1. Objective
Analyse customer repeat-purchase behaviour by grouping customers according to their first purchase month.

## 2. Dataset
- Source: UCI Online Retail II
- Identified customers analysed: 5,878
- Analysis period: December 2009 – December 2011

## 3. Methodology
- Identified each customer's first purchase month.
- Grouped customers into monthly cohorts.
- Calculated the number of unique customers purchasing in each subsequent month.
- Calculated retention percentage using the original cohort size as the denominator.

## 4. Key Findings

### December 2009 Cohort
- Initial customers: 955
- Month 2 returning customers: 337
- Month 2 retention: 35.29%

### January 2010 Cohort
- Initial customers: 383
- Month 2 returning customers: 79
- Month 2 retention: 20.63%

### February 2010 Cohort
- Initial customers: 374
- Month 2 returning customers: 89
- Month 2 retention: 23.80%

## 5. Business Insights
- Customer retention varies across acquisition cohorts.
- Some customers return after skipping one or more months.
- Businesses can use cohort analysis to identify changes in repeat-purchase behaviour.
- Targeted offers and customer engagement campaigns may help encourage repeat purchases.

## 6. Important Limitations
- Customers without Customer IDs were excluded.
- Retention represents customer activity in a particular month, not continuous month-by-month retention.
- Later cohorts have shorter observation periods.
- The findings describe historical purchasing behaviour and do not establish the causes of customer retention.

## 7. Output Files
- reports/cohort_customer_counts.csv
- reports/cohort_retention_rates.csv
- reports/cohort_retention_heatmap.png

## 8. Conclusion
Cohort analysis provides a structured way to understand repeat-purchase behaviour and compare customer groups over time. These insights can support customer retention and business intelligence decisions.
