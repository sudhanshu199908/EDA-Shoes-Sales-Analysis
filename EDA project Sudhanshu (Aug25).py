#!/usr/bin/env python
# coding: utf-8

# # Exploratory Data Analysis on Shoes Sales Dataset
# 
# ## Project Objective
# The objective of this project is to analyze the shoes sales dataset, clean the data, identify patterns, detect outliers, and generate business insights using Exploratory Data Analysis (EDA) techniques.

# In[1]:


# Importing required libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Setting visualization style
sns.set(style="whitegrid")

# Ignore warnings
import warnings
warnings.filterwarnings("ignore")


# # Loading the Dataset
# 
# The dataset is loaded using pandas to begin the exploratory data analysis process.

# In[2]:


df = pd.read_csv("shoes_sales_dataset.csv")


# # Preview of Dataset
# 
# Displaying the first 5 rows to understand the structure of the dataset.

# In[3]:


df.head()


# # Dataset Information
# 
# Checking:
# - Number of rows and columns
# - Column names
# - Data types
# - Missing values

# In[4]:


print("Shape of Dataset:", df.shape)

print("\nColumns in Dataset:\n")
print(df.columns)

print("\nDataset Information:\n")
df.info()


# # Data Type Conversion
# 
# Converting columns into appropriate data types for better analysis.

# In[5]:


df['Date'] = pd.to_datetime(df['Date'])


# In[6]:


df.info()


# # Missing Value Analysis
# 
# Checking missing values present in the dataset.

# In[7]:


missing_values = df.isnull().sum()

missing_values


# ### Observation
# 
# No missing values were found in the dataset.  
# This indicates that the dataset is complete and does not require missing value treatment.

# # Duplicate Record Analysis
# 
# Checking and removing duplicate records from the dataset.

# In[8]:


print("Duplicate Records:", df.duplicated().sum())


# ### Observation
# 
# No duplicate records were found in the dataset.  
# This indicates that the dataset is clean and does not require duplicate removal.

# # Statistical Summary
# 
# Generating summary statistics to understand distribution of numerical features.

# In[9]:


df.describe(include='all')


# ### Observation
# 
# The statistical summary provides insights into the distribution of numerical variables such as Price, Units Sold, and Revenue.  
# The dataset contains a wide range of revenue values, indicating variability in sales performance.

# # Distribution of Revenue
# 
# Analyzing the distribution of revenue using histogram.

# In[10]:


plt.figure(figsize=(8,5))

sns.histplot(df['Revenue_USD'], bins=20, kde=True)

plt.title("Distribution of Revenue")
plt.xlabel("Revenue (USD)")
plt.ylabel("Frequency")

plt.show()


# # Country-wise Sales Count
# 
# Visualizing count of records across countries.

# In[11]:


plt.figure(figsize=(8,5))

sns.countplot(x='Country', data=df)

plt.xticks(rotation=45)

plt.title("Country-wise Sales Count")
plt.xlabel("Country")
plt.ylabel("Count")

plt.show()


# # Outlier Detection
# 
# Using boxplot and IQR method to identify outliers.

# In[12]:


plt.figure(figsize=(8,4))

sns.boxplot(x=df['Revenue_USD'])

plt.title("Boxplot of Revenue")

plt.show()


# ### Observation
# 
# The boxplot shows the distribution of revenue values and highlights the presence of outliers.  
# A few sales records generated unusually high revenue compared to the majority of transactions.

# # Relationship Between Units Sold and Revenue
# 
# Scatter plot is used to analyze the relationship between the number of units sold and revenue generated.

# In[13]:


plt.figure(figsize=(8,5))

sns.scatterplot(x='Units_Sold', y='Revenue_USD', data=df)

plt.title("Units Sold vs Revenue")
plt.xlabel("Units Sold")
plt.ylabel("Revenue (USD)")

plt.show()


# ### Observation
# 
# The scatter plot shows a strong positive relationship between units sold and revenue generated.  
# As the number of units sold increases, the revenue also tends to increase significantly.

# # Correlation Analysis
# 
# Correlation analysis helps identify relationships between numerical variables in the dataset.

# In[14]:


corr = df[['Price_USD', 'Units_Sold', 'Revenue_USD']].corr()

corr


# In[15]:


plt.figure(figsize=(8,5))

sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')

plt.title("Correlation Matrix")

plt.show()


# ### Observation
# 
# The heatmap indicates a strong positive correlation between Units Sold and Revenue Generated (0.73).  
# Price and Revenue also show a moderate positive relationship (0.59).  
# 
# However, Price and Units Sold have almost no correlation, suggesting that product pricing does not significantly impact sales quantity.

# # Business Insights
# 
# Based on the exploratory data analysis, several important business insights were identified from the shoes sales dataset.

# In[16]:


df.groupby('Brand')['Revenue_USD'].mean().sort_values(ascending=False)


# ## Key Insights
# 
# - The dataset contains no missing values or duplicate records, indicating good data quality.
# - Revenue distribution shows the presence of some high-value sales outliers.
# - A strong positive relationship exists between Units Sold and Revenue Generated.
# - Product pricing has limited influence on the number of units sold.
# - Certain brands contribute more significantly to overall revenue generation.
# - The dataset demonstrates stable sales behavior across different categories and countries.
# 
# ### Recommendation
# 
# The company should focus on increasing product sales volume and strengthening high-performing brands, as Units Sold has the strongest impact on overall revenue generation.

# # Conclusion
# 
# This exploratory data analysis project successfully analyzed the shoes sales dataset using various statistical and visualization techniques.
# 
# The analysis identified important relationships between sales variables, detected outliers, and generated meaningful business insights. The findings suggest that revenue growth is primarily driven by increased sales volume rather than product pricing alone.
# 
# Overall, the project demonstrates how data analysis can support business decision-making by uncovering patterns, trends, and performance indicators within sales data.

# # Submitted by Sudhanshu Dhankhar, Batch: Aug25
