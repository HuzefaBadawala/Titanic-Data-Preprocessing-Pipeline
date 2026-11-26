# Titanic Data Preprocessing Pipeline

## Files
- `titanic_cleaned.csv`: Input cleaned Titanic dataset.
- `preprocess_titanic.py`: Script that performs all preprocessing steps.
- `processed_titanic.csv`: Transformed output ready for modelling.
- `requirements.txt`: Required Python dependency.

## Preprocessing steps
1. Load `titanic_cleaned.csv`.
2. Impute missing `Age` values with the median.
3. Create `FamilySize = SibSp + Parch + 1`.
4. One-hot encode `Sex` and `Embarked`. The original columns are replaced by indicator columns.
5. Save the result as `processed_titanic.csv`.

## Run
Install dependencies:

```bash
pip install -r requirements.txt
```

Run the script from this folder:

```bash
python preprocess_titanic.py
```

The script reads `titanic_cleaned.csv` and creates `processed_titanic.csv`.
