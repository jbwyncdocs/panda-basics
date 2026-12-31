import pandas as pd

df = pd.read_csv("employees_messy.csv",index_col="employee_id")

#print(df.loc[135])

# Remove Leading and Trailing spaces from name column
df['name'] = df['name'].str.strip()

# Get the Age of employees whose age is greater than 0 into filtered_data
filtered_age = df[(df['age']>0)]

#use fillna to fill the NaN values in age column with the mean of the age column
df['age'] = df['age'].fillna(filtered_age['age'].mean().round(0))

# use fillna to fill the department column with 'Unknown' where it is null or empty
df['department'] = df['department'].fillna('Unknown')

#trim department column to remove leading and trailing spaces and convert to uppercase
df['department']= df['department'].str.strip()
df['department'] = df['department'].str.upper()

# use fillna to fill the job_title column with 'Unknown' where it is null or empty
df['job_title'] = df['job_title'].fillna('Unknown')

#trim job_title column to remove leading and trailing spaces and convert to uppercase
df['job_title']= df['job_title'].str.strip()
df['job_title'] = df['job_title'].str.upper()

# use fillna to fill the city column with 'Unknown' where it is null or empty
df['city'] = df['city'].fillna('Unknown')

#trim city column to remove leading and trailing spaces and convert to uppercase
df['city']= df['city'].str.strip()
df['city'] = df['city'].str.title()

# use fillna to fill the experience column with '0' where it is null or empty
df['experience_years'] = df['experience_years'].fillna(0)

# use fillna to fill the salary_usd column with '0' where it is null or empty
df['salary_usd'] = df['salary_usd'].fillna(0)

# remove currency symbols and commas from salary column and convert to float
df['salary_usd'] = (df['salary_usd'].astype(str).str.replace(r'[\$,]', '', regex=True).str.strip())

# rating column -> fill NaN values with 0
df['rating'] = df['rating'].fillna(1.0)   

# remove leading and trailing spaces from remote column 
df['remote'] = df['remote'].str.strip()

df['remote'] = df['remote'].replace({'Y': 'Yes', 'N': 'No', ' ': 'No', '': 'No'})

# Convert join_date column to datetime format YYYY-MM-DD
df['join_date'] = pd.to_datetime(df['join_date'], format='mixed', dayfirst=True)

#drop duplicates based on employee_id column
df = df.drop_duplicates(subset=['name','department','join_date'])

df.to_csv("employees_cleaned.csv", index=True)
#print(df['join_date'].loc[141:191]) 

#df[name] = pd.tostring(df['name'].str.strip())
#print(df[name].loc[141:184])