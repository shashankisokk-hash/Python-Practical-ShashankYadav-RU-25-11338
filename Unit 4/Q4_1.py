# Name: Shashank Yadav
# Roll Number: RU-25-11338
# Unit: 4
# Question: 4.1

from pathlib import Path
from datetime import datetime,timedelta
from collections import Counter
p=Path(__file__).parent
with (p/'server.log').open('w') as f:
    for i in range(24):
        f.write(f"{datetime(2026,12,1)+timedelta(minutes=i)} {['INFO','WARNING','ERROR'][i%3]} Server request processed\n")
with (p/'server.log').open() as f: data=f.read()
lines=data.splitlines(); words=data.split()
levels=Counter(line.split()[2] for line in lines)
report=f'Lines: {len(lines)}\nWords: {len(words)}\nCharacters: {len(data)}\nSeverity: {dict(levels)}\nTop words: {Counter(words).most_common(5)}\n'
with (p/'report.txt').open('w') as f: f.write(report)
with (p/'audit.txt').open('a') as f: f.write(str(datetime.now())+' Execution completed\n')
print(report)
