#GENDER CLASSIFICATION PROGRAM USING MACHINE LEARNING

import pandas as pd
from sklearn import tree

print("GENDER CLASSIFICATION PROGRAM USING MACHINE LEARNING")
# Sample data: [height, weight, shoe size]

df = pd.read_excel("gender_model.xlsx")  # Load data from an Excel file

print(df.head())  # Display the first few rows of the DataFrame

x = df[['height', 'weight', 'shoe_size']].values
xlist = x.tolist()  # Convert to list for compatibility with sklearn
y = df['gender'].values
ylist = y.tolist()  # Convert to list for compatibility with sklearn

# Decision Tree Classifier
clf = tree.DecisionTreeClassifier()
clf = clf.fit(xlist, ylist)  # Fit the model with the training data


while (input("Do you want to classify another person? (yes/no): ").lower() == 'yes'):
    input_height = float(input("Enter height in cm: "))
    input_weight = float(input("Enter weight in kg: "))
    input_shoe_size = float(input("Enter shoe size: "))
    new_values = [[input_height, input_weight, input_shoe_size]]  # New data point to classify
    prediction = clf.predict(new_values)
    print(f"Prediction: {prediction}")

print("Exiting the program. Bye!")