import matplotlib.pyplot as plt
import seaborn as sns

tips = sns.load_dataset("tips")
print(tips.head())

#Task 1--Figure analysis .
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
tips = sns.load_dataset("tips")

# Group data by day and calculate total tips
tips_per_day = tips.groupby("day")["tip"].sum()
# Create figure
plt.figure(figsize=(8, 5))
# Create bar chart
plt.bar(tips_per_day.index, tips_per_day.values)

# Labels and title
plt.title("Total Tips Collected per Day")
plt.xlabel("Day")
plt.ylabel("Total Tip Amount")

# Display chart
plt.show()
#Task 2 — Seaborn Histogram
sns.histplot(data=tips, x="tip", bins=20, kde=True)

# Title
plt.title("Distribution of Tip Amounts")

# Show chart
plt.show()
#The histogram shows how tip amounts are distributed across customers. Most tips fall between $2 and $4, indicating that smaller tips are more common. The KDE curve smooths the distribution
# and helps highlight the overall trend and skewness of the data, showing that the
# distribution is right-skewed with fewer large tips.
#Task 3 — Seaborn Scatter Plot
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="day")

# Title
plt.title("Total Bill vs Tip Amount")

# Show chart
plt.show()
#The scatter plot shows a positive relationship between the total bill and the tip amount. As the total bill increases, the tip generally increases as well, although there is some variation among customers.
# Coloring by day helps reveal how tipping patterns vary across different days of the week.