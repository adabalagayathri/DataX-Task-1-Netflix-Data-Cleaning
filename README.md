# Netflix Movies and TV Shows — Data Cleaning and Preprocessing

## Project Overview
This project was completed as part of the DataX Data Analyst Internship — Task 1.

The objective was to clean and preprocess the Netflix Movies and TV Shows dataset using Python and Pandas.

## Dataset Information
- **Dataset:** Netflix Movies and TV Shows
- **Source:** [Kaggle — Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/netflix-shows)
- **Original Records:** 8,807
- **Columns:** 12

## Tools and Technologies
- Python
- Pandas
- NumPy
- Visual Studio Code

## Data Cleaning Steps
1. Loaded and explored the dataset.
2. Analyzed missing values and their percentages.
3. Replaced missing values in `director`, `cast`, `country`, `rating`, and `duration` with `Unknown`.
4. Checked for duplicate rows and removed duplicates if present.
5. Removed leading and trailing spaces from text columns.
6. Standardized content types.
7. Converted `date_added` into datetime format.
8. Validated column data types.
9. Identified potential outliers in `release_year`.
10. Exported the cleaned dataset as a CSV file.

## Results
- Original records: 8,807
- Final records: 8,807
- Original missing cells: 4,307
- Missing cells filled with `Unknown`: 4,297
- Missing `date_added` values retained: 10
- Duplicate rows found: 0
- Potential `release_year` outliers identified: 719

**Note:** Missing `date_added` values were retained because the actual dates were unavailable. Potential outliers were identified but not removed, since older release years may represent valid content.

## Project Structure
```text
DataX_Netflix_Data_Cleaning/
│
├── dataset/
│   └── netflix_titles.csv
│
├── output/
│   └── netflix_cleaned.csv
│
├── screenshots/
│
├── netflix_cleaning.py
│
└── README.md
```

## How to Run the Project

1. Clone this repository.
2. Install the required libraries:

```bash
pip install pandas numpy
```

3. Run the Python script:

```bash
python netflix_cleaning.py
```

4. Find the cleaned dataset in the `output` folder.

## Conclusion
The Netflix dataset was successfully cleaned and preprocessed using Python and Pandas. Missing values, duplicate records, text formatting, date conversion, data types, and potential outliers were examined to improve overall data quality.