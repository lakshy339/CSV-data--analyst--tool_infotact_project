import matplotlib.pyplot as plt

def analyze_data(df):

    print("First 5 rows:")
    print(df.head())

    print("\nTotal Rows:", len(df))

    print("\nColumns:")
    print(df.columns)

    if "Salary" in df.columns:
        print("\nAverage Salary:", df["Salary"].mean())
        print("Maximum Salary:", df["Salary"].max())
        print("Minimum Salary:", df["Salary"].min())

        df["Salary"].plot(kind="bar")
        plt.title("Salary Distribution")
        plt.xlabel("Employees")
        plt.ylabel("Salary")
        plt.show()
    if "Department" in df.columns and "Salary" in df.columns:
        print("\nAverage Salary by Department:")
        print(df.groupby("Department")["Salary"].mean())