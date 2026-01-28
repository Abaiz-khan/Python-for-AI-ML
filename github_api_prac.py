import requests
import pandas as pd
from datetime import datetime,timedelta

#calculate dates
today =  datetime.now()
week_ago  = today - timedelta(days=7)


def git_repo_allot(owner,repo):
    url = f"https://api.github.com/repos/{owner}/{repo}/commits"
    params = {
    "per_page": 100
    }

    response = requests.get(url, params=params)
    data = response.json()
    return data

data = git_repo_allot("pandas-dev","pandas")
print(data)
cleaned_data = [
    [author,date,len(message)] for row in data
    for author in [row['commit']['author']['name']]
    for date in [row['commit']['author']['date']]
    for message in [row['commit']['message']]
]
print(cleaned_data)

df = pd.DataFrame.from_records(cleaned_data, columns=[
    "author","date","message_length"
])

print(df)

def avg_commit_message_length(df):
    return df["message_length"].mean()
avg_commit_message_length=df["message_length"].mean()
print(f"average commit message length is {avg_commit_message_length} characters")

def commits_per_author(df):
    most_active_author = df["author"].value_counts().idxmax()
    total_commits = df["author"].value_counts().max()
    return most_active_author, total_commits

most_active_author, total_commits = commits_per_author(df)
print(f"most active author is {most_active_author} and the total commits he did were {total_commits}" )