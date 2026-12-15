# Movie Data Analysis

## 1. Project Description

This project explores movie data using Python. The main goal is to understand trends in movie releases, language distribution, and audience ratings. The project involves basic data exploration, data cleaning, statistical analysis, and visualization.


## 2. Dataset

- Dataset: The Movies Dataset
- Source: https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset
- File: movies_metadata.csv


## 3. Research Questions

- How has the number of movie releases changed over time?
- What are the most common languages among movies?
- How are movie ratings distributed?


## 4. Project Plan

- Explore the dataset.
- Identify and handle missing values.
- Clean and organize relevant data.
- Perform basic data analysis.
- Visualize the results.


## 5. Tools

- Python 3
- Python built-in CSV module
- Git and GitHub
- Linux Terminal


## 6. Project Files

- `explore.py`: Examines the dataset structure, missing values, and duplicate movie IDs.
- `clean.py`: Handles missing values and duplicate records and creates a cleaned dataset.
- `analyze.py`: Analyzes movie release years, original languages, and audience ratings.
- `.gitignore`: Excludes data files and temporary files from version control.


## 7. Initial Findings

- The original dataset contains 45,466 records and 24 columns.
- The release date column contains 87 missing values.
- There are 30 additional occurrences of duplicate movie IDs.


## 8. How to Run

- Download `movies_metadata.csv` from Kaggle and place it in the `data/` directory.
- Run the following commands in order:

    python3 explore.py
    python3 clean.py
    python3 analyze.py

