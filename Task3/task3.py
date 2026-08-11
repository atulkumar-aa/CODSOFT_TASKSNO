import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Style
sns.set_style("whitegrid")

# Load Dataset
df = pd.read_csv("superstore.csv")

# Create Dashboard
plt.figure(figsize=(15,10))

# -------------------------
# 1. Sales by Category
# -------------------------
plt.subplot(2,3,1)
sns.barplot(x="Category", y="Sales", data=df, estimator=sum)
plt.title("Sales by Category")
plt.xticks(rotation=20)

# -------------------------
# 2. Profit by Category
# -------------------------
plt.subplot(2,3,2)
sns.barplot(x="Category", y="Profit", data=df, estimator=sum)
plt.title("Profit by Category")
plt.xticks(rotation=20)

# -------------------------
# 3. Sales Distribution
# -------------------------
plt.subplot(2,3,3)
sns.histplot(df["Sales"], bins=10, kde=True)
plt.title("Sales Distribution")

# -------------------------
# 4. Sales vs Profit
# -------------------------
plt.subplot(2,3,4)
sns.scatterplot(x="Sales", y="Profit", data=df)
plt.title("Sales vs Profit")

# -------------------------
# 5. Category Share
# -------------------------
plt.subplot(2,3,5)
df["Category"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.ylabel("")
plt.title("Category Share")

# -------------------------
# 6. Correlation Heatmap
# -------------------------
plt.subplot(2,3,6)
sns.heatmap(
    df[["Sales","Profit","Quantity","Discount"]].corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlation")

plt.tight_layout()
plt.savefig("Dashboard.png", dpi=300)
plt.show()