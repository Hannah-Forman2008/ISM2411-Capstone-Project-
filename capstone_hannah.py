#==============================================
#Ism2411 Capstone - Shipping & Delivery Analysis
#Author: Hannah Forman
#Date: 2026-11-06

#==============================================
#Business Questions:
#==============================================
#1.Which carrier has the highest rate of on time delivery, while which one doesn't?
#2.Which month has the most frequent shipping delays & which one doesn't ?
#3.Are larger shipments ,units, associated with higher freight cost?

#==============================================
#AI DIsclosure:
#==============================================
#There is use of AI in this project, specifically the use of Chatgpt. This AI has been used
#to help explain how to change dates that are not formatted correctly. This in turn taught me 
#how to deal with different formatting issues and how to deal with them with both dates and also dealing
#with carrier names. Use of Ai on understanding matplotlib, specifically how to make graphs and changing
#colors of the graph.

#==============================================
#Import python package, 
#==============================================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#==============================================
#Loading dataset - capstone_shipment.csv
#==============================================
#Finds where the CSV file is located
data_file = "data/capstone_shipments.csv"

#Panda opens + reads the CSV file, stores info in df - dataframe
df = pd.read_csv(data_file)
print("Dataset loaded successfully!")

#DIsplays first 5 rows of the dataset
print(df.head())

#Sees the size of the dateset
print("Dataset size:", df.shape)

#Info on each column
print("\nColumn Information:")
df.info()

#Looking for missing information in dataset
print("\nMissing Values:")
print(df.isnull().sum())

#Summarizes numerical data in the dataset
print("\nSummary Statistics:")
print(df.describe())

#Observations:
#SHape of dataset: 5,000 rows X 10 columns
#Missing info - 19 missing values in ship date, 126 missing
#values in warehouse & 99 missing values for Actual days.
#Data type issues - Ship date is being seen as a text instead
#of a date. order value & Freigh cost is also being seen as a 
#text not a number.
#Data quality issues - Units have minimum of 0 & maximum
#of 9,999, unusual numbers. Some shipments have missing information
#in them, is an issue. Text formatting is inconsistant in names and
#dates in the shipments. 
#Categories in text column: Warehouse, carrier, date

#==============================================
#Cleaning dataset = Actual days
#==============================================
#changing NaN values to 0, this is to make sure there are no issues 
# with calculations or analysis later on. Also so there are no missing values.
df["Actual Days"] = df["Actual Days"].fillna(0)

#Converting Actual days to integers, as it represents days, which are
#whole numbers.
df["Actual Days"] = df["Actual Days"].astype(int)

#Printing to see if there are no missing values, making sure it works. 
print("\nMissing Actual Days:")
print(df["Actual Days"].isnull().sum())

#Printing Actual Days data type to check
print("\nActual Days Data Type:")
print(df["Actual Days"].dtype)

#==============================================
#Cleaning dataset = Ship Date
#==============================================
# Convert Ship Date into a date format. This is important because many of the dates
#are not in the same format. Which can make it hard to analyzethe data.
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="mixed", errors="coerce")

# Find shipments with missing or invalid Ship Dates, looking into this to delete
#missing or invalid dates because they are missing essential information
#for analysis. 
missing_dates = df[df["Ship Date"].isnull()]

#Display shipments that will be removed, this is to show which ones will be removed. This is put here
#to show the user which shipments will be removed before they are actually removed.
print("\nShipments with Missing or Invalid Dates:")
print(missing_dates[["Shipment ID", "Ship Date"]])

#Count how many shipments will be removed, to show how many will be deleted from the analysis. 
print("\nNumber of shipments to remove:")
print(df["Ship Date"].isnull().sum())

#Remove shipments with missing or invalid Ship Dates
df = df.dropna(subset=["Ship Date"])

# Display the cleaned Ship Dates, to check if it works. 
print("\nCleaned Ship Dates:")
print(df["Ship Date"].head(10))

#==============================================
#Cleaning dataset = Warehouse
#==============================================
#Finding shipments with missing warehouse information, doing this to find
#missing data in this section.
missing_warehouses = df[df["Warehouse"].isnull()]

#Removing shipments with no warehouse assigned, warehouse information
#is essential for analysis. 
df = df.dropna(subset=["Warehouse"])

#Displaying all the names written for Warehouses, checking for formatting changes if any.
print("\nWarehouse Names:")
print(df["Warehouse"].unique())

#==============================================
#Cleaning dataset = Carrier
#==============================================
#Looking at Carrier names, checking if there is formatting issues of the name.
print("\nCarrier Names:")
print(df["Carrier"].unique())

#Taking out extra spaces & capitalizations of the carrier names. 
df["Carrier"] = df["Carrier"].str.strip().str.title()

#Seeing what it looks like now again
print("\nCleaned Carrier Names:")
print(df["Carrier"].unique())

#Fixing issues again, on spelling and spacing
df["Carrier"] = df["Carrier"].str.replace("Gulf  Parcel", "Gulf Parcel")
df["Carrier"] = df["Carrier"].replace("Costal Express", "Coastal Express")

#Checking it again to see if Carrier names are now correct and consistent
print("\nFinal Carrier Names:")
print(df["Carrier"].unique())

#==============================================
#Cleaning dataset = Product Category
#==============================================
#CHecking names of product category might have, makin sure there consistant. 
print("\nProduct Categories:")
print(df["Product Category"].unique())

#==============================================
#Cleaning dataset = Units
#==============================================
#Finding units with zero units, this is an issue if there
#are issues with no units associated, don't know how how many
#units where bought.
zero_units = (df["Units"] == 0).sum()

#Printing the count of units with 0
print("\nNumber of Shipments with Zero Units:")
print(zero_units)

#Finding units with 9999 units, this is a unusual large amount, can be a placeholder
#or data entry issue. Can affect analysis if not removed.
placeholder_units = (df["Units"] == 9999).sum()

#Printing the count of units with 9999
print("\nNumber of Shipments with 9999 Units:")
print(placeholder_units)

#Removing the 9999 units in the dataset, large unusual amount. So it could be a
#placeholder or a data entry error.
df = df[df["Units"] != 9999]

#Checking the dataset to see if the 9999 units have been removed.
placeholder_units = (df["Units"] == 9999).sum()
print("\nNumber of Shipments with 9999 Units Remaining:")
print(placeholder_units)

#==============================================
#Cleaning dataset = Order Value
#==============================================
#Remove dollar sign from Order value, this is so it can br turned into
#just the number. This is important as it will allow us to do mathmateical
#operations on order value, which is important for analysis.
# Remove dollar signs and commas from Order Value
df["Order Value"] = df["Order Value"].str.replace("$", "", regex=False)
df["Order Value"] = df["Order Value"].str.replace(",", "", regex=False)

#Convert Order Value to float
df["Order Value"] = df["Order Value"].astype(float)

# Display Order Value data type, just to see if it worked
print("\nOrder Value Data Type:")
print(df["Order Value"].dtype)

#==============================================
#Cleaning dataset = Freight Cost
#==============================================
#Remove dollar signs and commas from Freight Cost to be able to turn it into a float. 
#Which is a numerical number, this will allow it to be able to do mathmatical operations
#which allow us to analyze it better.
df["Freight Cost"] = df["Freight Cost"].str.replace("$", "", regex=False)
df["Freight Cost"] = df["Freight Cost"].str.replace(",", "", regex=False)

#Convert Freight Cost to float
df["Freight Cost"] = df["Freight Cost"].astype(float)

#Display Freight Cost data type, just to make sure it worked
print("\nFreight Cost Data Type:")
print(df["Freight Cost"].dtype)

#Checking for negatives in freight cost
negative_freight = (df["Freight Cost"] < 0).sum()
print("\nNumber of Negative Freight Costs:")
print(negative_freight)

#Checking for zeros in freight cost
zero_freight = (df["Freight Cost"] == 0).sum()
print("Number of Zero Freight Costs:", zero_freight)

#Seperating the negative freight costs, as this would be seen for refunds
refunds = df[df["Freight Cost"] < 0]

#Separating the positive freight costs, norefunds so charges for freight
regular_shipments = df[df["Freight Cost"] >= 0]

#Checking, if seperation worked. Seperation of positive and negative freight costs
print("Number of Refund Shipments:", len(refunds))
print("Number of Regular Shipments:", len(regular_shipments))

#==============================================
#Cleaning dataset = Other cleaning and checks
#==============================================
#Remove duplicates
df = df.drop_duplicates()
print("Clean shape:", df.shape)

#Putting ship date
df = df.sort_values(by="Ship Date", ascending=True)

#Counting numbers of shipments remaining after cleaning. 
shipment_count = df["Shipment ID"].count()

print("\nTotal Number of Shipments Remaining:")
print(shipment_count)

#==============================================
#Descriptive Summary
#==============================================
#Summary statistics for numeric columns
print("\nDescriptive Statistics:")
print(df.describe())

#Number of shipments by warehouse
print("\nShipments by Warehouse:")
print(df.groupby("Warehouse")["Shipment ID"].count().sort_values(ascending=False))

#Number of shipments by carrier
print("\nShipments by Carrier:")
print(df.groupby("Carrier")["Shipment ID"].count().sort_values(ascending=False))

#Average actual delivery days by carrier
print("\nAverage Delivery Days by Carrier:")
print(df.groupby("Carrier")["Actual Days"].mean().sort_values(ascending=True))

#==============================================
#Businuess question 1
#==============================================
#1.Which carrier has the highest rate of on time delivery,
#while which one doesn"t?

#Excludes actual days that are 0, because this means they haven't been delivered yet
delivered = df[df["Actual Days"] > 0].copy()

#This is finding on time delivery, from promise day to actual days
delivered["On Time"] = delivered["Actual Days"] <= delivered["Promised Days"]

#On time delivery rate by carrier
print("\nOn Time Delivery Rate by Carrier:")
print(delivered.groupby("Carrier")["On Time"].mean().mul(100).round(2).to_string())

#==============================================
#Business Question 1 - Designing the Charts
#==============================================
carrier_colors = {
    "Blue Route Logistics": "#F0F7EA", 
    "Coastal Express": "#AAD480",      
    "Gulf Parcel": "#EEE59F",          
    "Swift Line Freight": "#75C97E"    
}
background_color = "#FFFAE0"

#==============================================
#On-Time Delivery Rate Chart
#==============================================
on_time_rate = delivered.groupby("Carrier")["On Time"].mean() * 100
fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor(background_color)
ax.set_facecolor(background_color)
bars = ax.bar(
    on_time_rate.index,
    on_time_rate.values,
    color=[carrier_colors[carrier] for carrier in on_time_rate.index],
    edgecolor="#5B7650",
    linewidth=2
)
# Add percentages above each bar
for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.2f}%",
        ha="center",
        va="bottom"
    )
ax.set_title("On-Time Delivery Rate by Carrier")
ax.set_xlabel("Carrier")
ax.set_ylabel("On-Time Delivery Rate (%)")
ax.tick_params(axis="x", rotation=15)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig("charts/on_time_delivery.png", dpi=150, bbox_inches="tight")
plt.show()

#==============================================
#Business Question 1 - Finding
#==============================================
#Coastal Express had the highest on time delivery rate at 92.41%,
#,while Gulf Parcel had the lowest on time delivery rate at 61.35%

#==============================================
#Business Question 2
#==============================================
#2. Which months have the most frequent shipping delays & which ones don't ?

#Excludes actual days that are 0, because this means they haven't been delivered yet
delivered = df[df["Actual Days"] > 0].copy()

#Finding delayed shipments
delivered["Delayed"] = delivered["Actual Days"] > delivered["Promised Days"]

#Finding shipments by months
monthly_delays = delivered.groupby(
    delivered["Ship Date"].dt.month
).agg(
    Total_Shipments=("Delayed", "count"),
    Delayed_Shipments=("Delayed", "sum")
)

#Finding the percentage of shipment delays by month
monthly_delays["Delay_Rate"] = (
    monthly_delays["Delayed_Shipments"] /
    monthly_delays["Total_Shipments"] * 100
).round(2)

#Putting the months in calendar order
import calendar
monthly_delays.index = monthly_delays.index.map(
    lambda month: calendar.month_name[month]
)

#Printing the monthly shipping delays by month
print("\nShipping Delays by Month:")
print(monthly_delays.to_string())

#Finding which months have the most shipping delays
most_delays = monthly_delays["Delayed_Shipments"].idxmax()
print("\nMonth with the Most Delays:", most_delays)

#Finding which months have the fewest shipping delays
fewest_delays = monthly_delays["Delayed_Shipments"].idxmin()
print("Month with the Fewest Delays:", fewest_delays)

#==============================================
#Business Question 2 - Designing the Chart
#==============================================
from matplotlib.colors import LinearSegmentedColormap
ombre_colors = [
    "#7B75C9", 
    "#80A4D4",  
    "#EAF7ED",  
    "#E0FAFF"   
]
ombre_cmap = LinearSegmentedColormap.from_list(
    "monthly_ombre",
    ombre_colors
)
bar_colors = [
    ombre_cmap(i / max(len(monthly_delays) - 1, 1))
    for i in range(len(monthly_delays))
]
background_color = "#9FE2EE"

#==============================================
#Creating Delayed Shipments by Month Chart
#==============================================
fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor(background_color)
ax.set_facecolor(background_color)
bars = ax.bar(
    monthly_delays.index,
    monthly_delays["Delayed_Shipments"],
    color=bar_colors,
    edgecolor="#55558A",
    linewidth=2.5
)
# Add number of delays above each bar
for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{int(height)}",
        ha="center",
        va="bottom"
    )
ax.set_title("Shipping Delays by Month")
ax.set_xlabel("Month")
ax.set_ylabel("Number of Delayed Shipments")
ax.tick_params(axis="x", rotation=30)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig("charts/monthly_shipping_delays.png", dpi=150, bbox_inches="tight")
plt.show()

#==============================================
#Business Question 2 - Findings
#==============================================
#December has the highest shipping delays with more then 
#174 delays, while January has the fewest with 51 delays.

#==============================================
#Business Question 3
#==============================================
#3.Are larger shipments ,units, associated 
#with higher freight cost?

#Excludes the negative freight cost, negative represents refund
regular_shipments = df[df["Freight Cost"] >= 0].copy()

#Calculating the correlation between Shipment units & freight cost
correlation = regular_shipments["Units"].corr(
    regular_shipments["Freight Cost"]
)
#Printing correlation
print("\nCorrelation Between Units and Freight Cost:")
print(round(correlation, 2))

#==============================================
#Business Question 3 - Designing the Chart
#==============================================
from matplotlib.colors import LinearSegmentedColormap
ombre_colors = [
    "#FA9058",  # Sè Lè Orange
    "#FECC64",  # Quing Yellow
    "#FCEABC"   # Sun Drenched
]
ombre_cmap = LinearSegmentedColormap.from_list(
    "orange_yellow_ombre", ombre_colors
)
background_color = "#B5D8FF"  # Azure Sky
fig, ax = plt.subplots(figsize=(10, 6))
fig.patch.set_facecolor(background_color)
ax.set_facecolor(background_color)

#==============================================
#Creating Scatterplot Showing Units vs. Freight Costs
#==============================================
ax.scatter(
    regular_shipments["Units"],
    regular_shipments["Freight Cost"],
    c=regular_shipments["Units"],
    cmap=ombre_cmap,
    edgecolor="#9B765D",
    linewidth=0.5,
    alpha=0.75
)
ax.set_title("Shipment Units vs. Freight Cost")
ax.set_xlabel("Number of Units")
ax.set_ylabel("Freight Cost ($)")
ax.grid(alpha=0.25)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig("charts/units_vs_freight_cost.png", dpi=150, bbox_inches="tight")
plt.show()

#==============================================
#Business Question 3 - Findings
#==============================================
#Shipment units and freight costs has a positive correlation of
#0.62, showing shipments with more units have higher freight costs.

#==============================================
#Saving Cleaned Dataset
#==============================================
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")
print("Final rows:", len(df))