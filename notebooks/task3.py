#!/usr/bin/env python
# coding: utf-8

# # Task 3 - NumPy, Pandas and Matplotlib
# 
# ## Employee Data Analysis
# 
# Objective: Perform numerical analysis, data cleaning,
# department aggregation, dataset merging and visualization.

# 

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

BASE = Path.cwd()

if not (BASE / "data").exists():
    BASE = BASE.parent

DATA = BASE / "data"
REPORTS = BASE / "reports"

REPORTS.mkdir(exist_ok=True)

print("Libraries imported successfully")
print("Project location:", BASE)


# In[ ]:





# ## Numpy Student Marks Analysis

# 

# In[2]:


marks = np.array([
    [75, 80, 85],
    [65, 70, 75],
    [90, 85, 95],
    [80, 75, 85]
])

print("Marks Array:")
print(marks)

print("\nShape:", marks.shape)

print("\nStudent averages:")
print(marks.mean(axis=1))

print("\nSubject averages:")
print(marks.mean(axis=0))

grace_marks = marks + 5

print("\nAfter adding 5 grace marks:")
print(grace_marks)

weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(marks, weights)

print("\nWeighted Scores:")
print(weighted_scores)


# In[ ]:





# ## Employee Dataset Exploration

# 

# In[3]:


df = pd.read_csv(DATA / "employees.csv")

print("Employee Dataset:")
display(df)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
display(df.describe())

print("\nLOC Example:")
display(df.loc[0:2, ["name", "salary"]])

print("\nILOC Example:")
display(df.iloc[0:3, 0:3])

print("\nEmployees earning above 50000:")
display(df[df["salary"] > 50000])

print("\nChennai Employees:")
display(df[df["city"] == "Chennai"])


# In[ ]:





# ## Data Cleaning

# 

# In[4]:


dirty_df = df.copy()

# Introduce two missing salaries
dirty_df.loc[0, "salary"] = np.nan
dirty_df.loc[1, "salary"] = np.nan

# Introduce one duplicate row
dirty_df = pd.concat(
    [dirty_df, dirty_df.iloc[[2]]],
    ignore_index=True
)

dirty_df.to_csv(
    DATA / "dirty_employees.csv",
    index=False
)

print("Before Cleaning:")
display(dirty_df)

print("\nMissing Values:")
print(dirty_df.isnull().sum())

print("\nDuplicate Rows:")
print(dirty_df.duplicated().sum())


# In[ ]:





# In[5]:


clean_df = dirty_df.copy()

clean_df = clean_df.drop_duplicates()

clean_df["salary"] = pd.to_numeric(
    clean_df["salary"],
    errors="coerce"
)

median_salary = clean_df["salary"].median()

clean_df["salary"] = clean_df["salary"].fillna(
    median_salary
)

clean_df["salary"] = clean_df["salary"].astype(int)
clean_df["id"] = clean_df["id"].astype(int)

clean_df = clean_df.reset_index(drop=True)

print("Median Salary:", median_salary)

print("\nCleaned Dataset:")
display(clean_df)

print("\nMissing Values:")
print(clean_df.isnull().sum())

print("\nDuplicate Rows:")
print(clean_df.duplicated().sum())

print("\nTotal Rows:", len(clean_df))

clean_df.to_csv(
    DATA / "clean_employees.csv",
    index=False
)


# In[ ]:





# ## Department Salary Analysis

# 

# In[6]:


department_summary = clean_df.groupby(
    "department"
).agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

department_summary["average_salary"] = (
    department_summary["average_salary"].round(2)
)

display(department_summary)

department_summary.to_csv(
    REPORTS / "department_summary.csv",
    index=False
)


# In[ ]:





# ## Department Data Merging

# 

# In[7]:


departments = pd.read_csv(
    DATA / "departments.csv"
)

print("Department Dataset:")
display(departments)

inner_join = pd.merge(
    clean_df,
    departments,
    on="department",
    how="inner"
)

left_join = pd.merge(
    clean_df,
    departments,
    on="department",
    how="left"
)

outer_join = pd.merge(
    clean_df,
    departments,
    on="department",
    how="outer",
    indicator=True
)

print("\nInner Join:")
display(inner_join)

print("\nLeft Join:")
display(left_join)

print("\nOuter Join:")
display(outer_join)

no_employees = outer_join.loc[
    outer_join["_merge"] == "right_only",
    "department"
].tolist()

print("\nDepartments with no employees:")
print(no_employees)

inner_join.to_csv(
    REPORTS / "inner_join.csv",
    index=False
)

left_join.to_csv(
    REPORTS / "left_join.csv",
    index=False
)

outer_join.to_csv(
    REPORTS / "outer_join.csv",
    index=False
)


# In[ ]:





# ## Chart 1 - Average Salary by Department

# 

# In[8]:


plt.figure(figsize=(9, 5))

plt.bar(
    department_summary["department"],
    department_summary["average_salary"],
    color="steelblue",
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    REPORTS / "bar_chart.png",
    dpi=300
)

plt.show()

print(
    "Insight: Finance has the highest average salary, "
    "but it has only one employee."
)


# In[ ]:




