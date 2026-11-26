from pathlib import Path
import pandas as pd

def preprocess_titanic(input_file="titanic_cleaned.csv",
                       output_file="processed_titanic.csv"):
    if not Path(input_file).exists():
        raise FileNotFoundError(f"Cannot find {input_file}")

    df = pd.read_csv(input_file)

    # 1. Impute missing Age values using the median
    df["Age"] = df["Age"].fillna(df["Age"].median())

    # 2. Create FamilySize
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

    # 3. One-hot encode Sex and Embarked
    df = pd.get_dummies(df, columns=["Sex", "Embarked"], dtype=int)

    # 4. Save processed data
    df.to_csv(output_file, index=False)
    print(f"Saved {output_file}")
    print(f"Dataset shape: {df.shape}")
    print(f"Missing Age values: {df['Age'].isna().sum()}")
    return df

if __name__ == "__main__":
    preprocess_titanic()
