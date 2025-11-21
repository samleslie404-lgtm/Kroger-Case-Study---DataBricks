# Kroger Case Study - Sam Leslie - N01369678 
#raw data for inspection 
import pandas as pd 
df_raw = pd.read_csv("Kroger_CSD.csv") 
display(df_raw) 
#raw data summary 
total_rows = df_raw.shape[0] 
null_values = df_raw.isnull().sum().sum() 
cleaned_rows = total_rows - df_raw.dropna().shape[0] 

summary = { 
#     "Total Rows": total_rows, 
#     "Null Values": null_values, 
#     "Rows Cleaned": cleaned_rows 
# } 
display(pd.DataFrame([summary])) 



# COMMAND ---------- 

#summary of df 
import pandas as pd 
df = pd.read_csv("Kroger_CSD.csv") 
total_rows = df.shape[0] 
null_values = df.isnull().sum().sum() 
cleaned_rows = total_rows - df.dropna().shape[0] 

summary = { 
#     "Total Rows": total_rows, 
#     "Null Values": null_values, 
#     "Rows Cleaned": cleaned_rows 
# } 
display(pd.DataFrame([summary])) 

# COMMAND ---------- 

#counting null values 
total_rows = df.shape[0] 
# nulls_before = df.isnull().sum() 

summary = { 
#     "Total Rows": total_rows, 
#     "Null Values": nulls_before.to_dict(), 
# } 
display(pd.DataFrame([summary])) 



# COMMAND ---------- 

# Cleaning of data types 
df["Dates"] = pd.to_datetime(df["Dates"], errors='coerce') 
df["Spend"] = df["Spend"].astype(str).str.replace("$", "", regex=False).str.replace(",", "", 
# regex=False) 
df["Spend"] = pd.to_numeric(df["Spend"], errors="coerce").round(2) 
pd.set_option("display.float_format", "{:.2f}".format) 
df["Start of Week"] = pd.to_datetime(df["Start of Week"], errors='coerce') 
df["Tactic_Start_Date"] = pd.to_datetime(df["Tactic_Start_Date"], errors='coerce') 
df["Tactic_End_Date"] = pd.to_datetime(df["Start of Week"], errors='coerce') 

# Display each column and its data type 
# column_types = {k: str(v) for k, v in df.dtypes.to_dict().items()} 
display(pd.DataFrame(list(column_types.items()), columns=["Column", "Data Type"])) 

# Summary of cleaned data 

total_rows = df.shape[0] 

# spend_cleaned = total_rows - df["Spend"].dropna().shape[0] 
# dates_changed = df["Dates"].notna().sum() 
# start_of_week_changed = df["Start of Week"].notna().sum() 
# tactic_start_date_changed = df["Tactic_Start_Date"].notna().sum() 
# tactic_end_date_changed = df["Tactic_End_Date"].notna().sum() 

summary = { 
#     "Total Rows": total_rows, 
#     "Spend Cleaned": spend_cleaned, 
#     "Dates Changed": dates_changed, 
#     "Start of Week Changed": start_of_week_changed, 
#     "Tactic Start Date Changed": tactic_start_date_changed, 
#     "Tactic End Date Changed": tactic_end_date_changed 
# } 

display(pd.DataFrame([summary])) 
display(df) 



# COMMAND ---------- 

# Cleaning of null values 
avg_spend = round(df["Spend"].mean(), 2) 
df = df.fillna(value={"Spend": avg_spend, 'Tactic_Group': "N/A", 'Tactic': "N/A", 
# 'Tactic_Start_Date': "N/A", 'Tactic_End_Date': "N/A", 'Retailer': "N/A", 'Program': "N/A", 'Brand': 
# "N/A", 'Platform': "N/A", 'Week of Year': "N/A", 'Fiscal_Year': "N/A", 'Dates': "N/A", 'Start of 
# Week': "N/A"}) 

# Calculate the number of values changed for each column 
values_changed = df.isnull().sum() 
summary_2 = { 
#     "Values Changed": values_changed.to_dict(), 
#     "Total Rows": total_rows, 
# } 
display(pd.DataFrame([summary_2])) 
display(df) 



# COMMAND ---------- 

# Copy dataframe for analysis 
df_clean = df.copy() 


# COMMAND ---------- 

# Display tactic total spending 
tactic_spend = df_clean.groupby("Tactic").agg(total_spend=("Spend", 
# "sum")).reset_index().sort_values("total_spend", ascending=False) 
display(tactic_spend) 

# Display tactics with the most and least spend 
most_least_spend = pd.concat([tactic_spend.head(1), tactic_spend.tail(1)]).round(2) 

display(most_least_spend) 


# COMMAND ---------- 

# Tactics over time grouped in quarter periods from 2022-2024, cumulative 
df_clean['Quarter'] = pd.PeriodIndex(df_clean['Dates'], freq='Q').astype(str) 
df_clean['Cumulative_Spend'] = df_clean.groupby('Tactic')['Spend'].cumsum() 
pivot_df = df_clean.pivot_table(index='Quarter', columns='Tactic', values='Cumulative_Spend', 
# aggfunc='last').fillna(method='ffill').fillna(0).round(2) 
pivot_df = pivot_df.reset_index() 
pivot_df.columns = [f"{col}" for col in pivot_df.columns] 
display(pivot_df) 

# Print a list of the sum of each tactic spend across all quarters 
# tactic_sum_spend = df_clean.groupby('Tactic')['Spend'].sum().reset_index().sort_values('Spend', 
# ascending=False) 
display(tactic_sum_spend) 


# COMMAND ---------- 

# visualization of tactics over time with cumulative labels and more decimal precision 
import matplotlib.pyplot as plt 

# Limit to the top 5 tactics in terms of total spend 
top_5_tactics = tactic_spend.head(5)['Tactic'] 
pivot_df_top_5 = pivot_df[['Quarter'] + top_5_tactics.tolist()] 

pivot_df_top_5.set_index('Quarter', inplace=True) 
ax = pivot_df_top_5.plot(kind='line', figsize=(12, 6), marker='o') 
plt.title('Cumulative Spending on Top 5 Tactics Over Time') 
plt.xlabel('Quarter') 
plt.ylabel('Cumulative Spend (in Millions)') 
plt.legend(title='Tactic') 
plt.grid(True) 
plt.xticks(rotation=45) 
plt.tight_layout() 

display(plt) 


# COMMAND ---------- 

# Display platform total spending 

platform_spend = df_clean.groupby("Platform").agg(total_spend=("Spend", 
# "sum")).reset_index().sort_values("total_spend", ascending=False).round(2) 
display(platform_spend) 

# Display platform with the most and least spend 
most_least_spend_platform = pd.concat([platform_spend.head(1), 
platform_spend.tail(1)]).round(2) 

display(most_least_spend_platform) 

# Display top 10 platforms by spend 
# top_10_platform_spend = platform_spend.head(10) 
display(top_10_platform_spend) 


# COMMAND ---------- 

#platform spend over time grouped in quarter periods from 2022-2024, cumulative 
df_clean['Quarter'] = pd.PeriodIndex(df_clean['Dates'], freq='Q').astype(str) 
df_clean['Cumulative_Spend'] = df_clean.groupby('Platform')['Spend'].cumsum() 
pivot_df = df_clean.pivot_table(index='Quarter', columns='Platform', 
# values='Cumulative_Spend', aggfunc='last').fillna(method='ffill').fillna(0).round(2) 
pivot_df = pivot_df.reset_index() 
pivot_df.columns = [f"{col}" for col in pivot_df.columns] 
display(pivot_df) 

# Print a list of the sum of each tactic spend across all quarters 
# platform_sum_spend = 
df_clean.groupby('Platform')['Spend'].sum().reset_index().sort_values('Spend', 
# ascending=False) 
display(platform_sum_spend) 

# COMMAND ---------- 

# visualization of platform spend over time with cumulative labels and more decimal precision 
import matplotlib.pyplot as plt 

# Limit to the top 5 platform in terms of total spend 
top_5_platforms = platform_spend.head(5)['Platform'] 
pivot_df_top_5_platform = pivot_df[['Quarter'] + top_5_platforms.tolist()] 

pivot_df_top_5_platform.set_index('Quarter', inplace=True) 
ax = pivot_df_top_5_platform.plot(kind='line', figsize=(12, 6), marker='o') 
plt.title('Cumulative Spending on Top 5 Platforms Over Time') 
plt.xlabel('Quarter') 
plt.ylabel('Cumulative Spend (in Millions)') 
plt.legend(title='Platform') 
plt.grid(True) 
plt.xticks(rotation=45) 
plt.tight_layout() 

display(plt) 


# COMMAND ---------- 

# Display tactic group total spending 
tactic_group_spend = df_clean.groupby("Tactic_Group").agg(total_spend=("Spend", 
# "sum")).reset_index().sort_values("total_spend", ascending=False) 
display(tactic_group_spend) 

# Display tactic groups with the most and least spend 
most_least_spend = pd.concat([tactic_group_spend.head(1), 
tactic_group_spend.tail(1)]).round(2) 

display(most_least_spend) 

# COMMAND ---------- 

#tactic group spend over time grouped in quarter periods from 2022-2024, cumulative 
df_clean['Quarter'] = pd.PeriodIndex(df_clean['Dates'], freq='Q').astype(str) 
df_clean['Cumulative_Spend'] = df_clean.groupby('Tactic_Group')['Spend'].cumsum() 
pivot_df = df_clean.pivot_table(index='Quarter', columns='Tactic_Group', 
# values='Cumulative_Spend', aggfunc='last').fillna(method='ffill').fillna(0).round(2) 
pivot_df = pivot_df.reset_index() 
pivot_df.columns = [f"{col}" for col in pivot_df.columns] 
display(pivot_df) 

# Print a list of the sum of each tactic spend across all quarters 
# tactic_group_sum_spend = 
df_clean.groupby('Tactic_Group')['Spend'].sum().reset_index().sort_values('Spend', 
# ascending=False) 
display(tactic_group_sum_spend) 

# COMMAND ---------- 

# visualization of tactic group spend over time with cumulative labels and more decimal 
# precision 
import matplotlib.pyplot as plt 


pivot_df_tactic_group = pivot_df[['Quarter'] + tactic_group_sum_spend['Tactic_Group'].tolist()] 

pivot_df_tactic_group.set_index('Quarter', inplace=True) 
ax = pivot_df_tactic_group.plot(kind='line', figsize=(12, 6), marker='o') 
plt.title('Cumulative Spending on Tactic Groups Over Time') 
plt.xlabel('Quarter') 
plt.ylabel('Cumulative Spend (in Millions)') 
plt.legend(title='Tactic Group') 
plt.grid(True) 
plt.xticks(rotation=45) 
plt.tight_layout() 

display(plt) 


# COMMAND ---------- 

df_clean['Monthly'] = pd.PeriodIndex(df_clean['Dates'], freq='M').astype(str) 
monthly_spend_sum = df_clean.groupby('Monthly')['Spend'].sum().reset_index() 
monthly_spend_sum.columns = ['Month', 'Total_Spend'] 
display(monthly_spend_sum) 

# COMMAND ---------- 

#visualization of total spend over time with trendline and r value 
import matplotlib.pyplot as plt 
from scipy.stats import linregress 
import numpy as np 

df_clean['Monthly'] = pd.PeriodIndex(df_clean['Dates'], freq='M').astype(str) 
monthly_spend_sum = df_clean.groupby('Monthly')['Spend'].sum().reset_index() 

x = np.arange(len(monthly_spend_sum)) 
y = monthly_spend_sum['Spend'].values 
slope, intercept, r_value, p_value, std_err = linregress(x, y) 
trendline = slope * x + intercept 

fig, ax = plt.subplots(figsize=(12, 6)) 
ax.plot(monthly_spend_sum['Monthly'], y, marker='o', label='Total Spend') 
ax.plot(monthly_spend_sum['Monthly'], trendline, color='red', linestyle='--', label=f'Trendline 
# (r={r_value:.2f})') 
ax.set_title('Total Spending Over Time') 
ax.set_xlabel('Monthly') 
ax.set_ylabel('Total Spend (in Millions)') 
ax.grid(True) 
ax.set_xticks(monthly_spend_sum['Monthly']) 
ax.set_xticklabels(monthly_spend_sum['Monthly'], rotation=45) 
ax.legend() 
plt.tight_layout() 

display(plt) 


# COMMAND ---------- 

#Insights: This data set shows an overall upward trend in spending on marketing campaigns 
# over time, with a slight increase in spending in the last few months. The trendline shows a 
# positive correlation between time and spending, with an r value of 0.20. When comparing total 
# spend on tactic groups over time, Digital Media far surpasses all other groups, suggesting an 
# increasing focus on digital marketing strategies.  
#Based on these trends in marketing spending, it seems that digital marketing spend is more 
# valuable than other marketing strategies. In order to optimize spend, it would be worthwhile to 
# reallocate budget from other tactic groups to digital media strategies. 
