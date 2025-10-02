import os
import pandas as pd
from pathlib import Path

# Load the tab-separated rating dataset
rating = pd.read_csv('leetcode_problem_rating/ratings.txt', sep='\t')
rating = rating[['ID', 'Title', 'Rating']]

# Get all CSV files in leetcode-company-wise-problems
csv_files = list(Path('leetcode-companywise-interview-questions').rglob('*.csv'))

# Sort for consistent ordering
csv_files.sort()

print(f"Total CSV files found: {len(csv_files)}\n")

if os.path.exists('output') == False:
    os.mkdir('output')

# Display all paths
for path in csv_files:
    company_name = path.parent.name  # Gets the last second folder name
    
    if os.path.exists(f'output/{company_name}') == False:
        os.mkdir(f'output/{company_name}')

    # Create README.md if it doesn't exist
    if os.path.exists(f'output/{company_name}/README.md') == False:
        with open(f'output/{company_name}/README.md', 'w') as f:
            f.write(f'# {company_name.title()} Interview Questions Summary\n')
    
    company_problems = pd.read_csv(path)[['ID', 'Difficulty']]
    result = pd.merge(rating, company_problems, on='ID', how='inner')
    # Keep only ID, Title, and Rating columns
    result.to_csv(f'output/{company_name}/{path.name}', index=False)

    # Append statistics to README.md
    with open(f'output/{company_name}/README.md', 'a') as f:
        f.write(f'\n## Rating: {path.stem.title()}\n\n')
        f.write(f'```\n{result["Rating"].describe()}\n```\n')