import pandas as pd

# Step 1: Load the cleaned data
df = pd.read_csv("D:\\smart expense categorizer\\data\\cleaned_data.csv")

# Step 2: Define category keywords
categories = {
    "Food": ["restaurant", "mcdonald", "grocery", "coffee", "cafe", "supermarket", "lunch", "dinner"],
    "Travel": ["uber", "bus", "flight", "taxi", "ride", "fare"],
    "Subscriptions": ["netflix", "spotify", "icloud", "subscription", "sub"],
    "Entertainment": ["cinema", "movie", "theatre"],
}

# Step 3: Function to categorize each expense
def categorize_expense(description):
    desc = str(description).lower()  # convert to lowercase for matching
    for category, keywords in categories.items():
        for word in keywords:
            if word in desc:
                return category
    return "Other"  # default if no match found

# Step 4: Apply categorization
df["Category"] = df["Description"].apply(categorize_expense)

# Step 5: Display categorized data
print("---- Categorized Data ----")
print(df.head(10))

# Step 6: Save categorized data
df.to_csv("categorized_expenses.csv", index=False)

print("\n Categorization complete! File saved as 'categorized_expenses.csv'")
