#!/usr/bin/env python
# coding: utf-8

# In[1]:


import os
print(os.getcwd())
print(os.listdir())


# In[2]:


import os, shutil, glob

base = r"C:\Users\David\SWYNEX-Data-Cleaning-Preparation"
os.makedirs(base + r"\raw", exist_ok=True)
os.makedirs(base + r"\cleaned", exist_ok=True)

# search common places for the file
places = [r"C:\Users\David\Downloads", r"C:\Users\David\Desktop",
          r"C:\Users\David\Documents", r"C:\Users\David\OneDrive\Documents"]
found = []
for p in places:
    found += glob.glob(p + r"\**\Online*Retail*.xlsx", recursive=True)
print(found)

if found:
    shutil.copy(found[0], base + r"\raw\Online_Retail.xlsx")
print(os.listdir(base + r"\raw"))


# In[3]:


import pandas as pd

base = r"C:\Users\David\SWYNEX-Data-Cleaning-Preparation"
df = pd.read_excel(base + r"\raw\Online_Retail.xlsx")
df_raw = df.copy()
print(df.shape)


# In[4]:


# 1. Fix data types
df["InvoiceNo"]   = df["InvoiceNo"].astype(str).str.strip()
df["StockCode"]   = df["StockCode"].astype(str).str.strip().str.upper()
df["CustomerID"]  = df["CustomerID"].astype("Int64").astype("string")

# 2. Standardise text
df["Description"] = df["Description"].str.strip().str.upper()
df["Country"]     = df["Country"].str.strip()

print(df.dtypes)
print(df.isna().sum())

# 3. Save a fast-loading copy of the raw data
df_raw.to_csv(base + r"\raw\Online_Retail.csv", index=False)


# In[5]:


# Are blank-description rows real sales?
nodesc = df[df["Description"].isna()]
print(nodesc["UnitPrice"].describe())
print((nodesc["UnitPrice"] == 0).mean())
print(nodesc["CustomerID"].isna().mean())


# In[6]:


df = df.dropna(subset=["Description"])

df["CustomerID_missing"] = df["CustomerID"].isna()
df["CustomerID"] = df["CustomerID"].fillna("UNKNOWN")

print(df.shape)
print(df.isna().sum())


# In[7]:


print(df.duplicated().sum())
print(df[df.duplicated(keep=False)].sort_values(["InvoiceNo","StockCode"]).head(10))

df = df.drop_duplicates()
print(df.shape)


# In[8]:


df["IsCancelled"] = df["InvoiceNo"].str.startswith("C")

print(df["IsCancelled"].sum())
print(((df["Quantity"] <= 0) & ~df["IsCancelled"]).sum())   # negative qty, not cancellations
print((df["UnitPrice"] <= 0).sum())

# non-product stock codes (postage, fees, samples...)
nonprod = df[df["StockCode"].str.match(r"^[A-Z]+$")]
print(nonprod["StockCode"].value_counts().head(10))


# In[9]:


# keep cancellations, but flagged, in a separate table
cancelled = df[df["IsCancelled"]].copy()
df = df[~df["IsCancelled"]]

# remove invalid sales rows
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# remove non-product codes
df = df[~df["StockCode"].isin(["POST","D","M","BANK CHARGES","CRUK","DOT","AMAZONFEE","S","B"])]

# add total
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

print(df.shape, cancelled.shape)


# In[10]:


df = df[df["StockCode"] != "DOT"]
print(df.shape)


# In[11]:


df.to_csv(base + r"\cleaned\online_retail_clean.csv", index=False)
cancelled.to_csv(base + r"\cleaned\online_retail_cancellations.csv", index=False)

print("Before:", df_raw.shape, "| After:", df.shape)
print(df.isna().sum().sum(), df.duplicated().sum())


# In[12]:


df = df.drop(columns=["IsCancelled"])


# In[13]:


df.head(10000).to_csv(base + r"\cleaned\online_retail_clean_sample.csv", index=False)
print(df.shape)

