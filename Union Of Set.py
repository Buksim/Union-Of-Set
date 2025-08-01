# Create the Two Sets Of Two Guests Lists
Set1 = {'Amanda', 'Bob', 'Cyril', 'Daniel', 'Emmanuella'}
Set2 = {'Bob', 'Daniel', 'Victor', 'Xavier', 'Yvonne', 'Zara'}

# Find Union Of The Two Sets
Union = Set1.union(Set2)

# Converting Set Into List
# To Find Total Number Of Guests To Invite to the Party
Total_Guests = list(Union)

print("Total Number Of Guests To Invite to the Party Are - ", len(Total_Guests))
print("Guest List - ", Total_Guests)