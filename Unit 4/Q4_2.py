# Name: Shashank Yadav
# Roll Number: RU-25-11338
# Unit: 4
# Question: 4.2

import csv,json,xml.etree.ElementTree as ET
from pathlib import Path
from statistics import mean
from collections import Counter
from html import escape
p=Path(__file__).parent
fields=['ID','Name','Branch','Score','Status']
with (p/'students.csv').open('w',newline='') as f:
    w=csv.writer(f); w.writerow(fields)
    for i in range(12):
        score=35+i*5; w.writerow([i+1,f'Student {i+1}', ['CSE','AIML'][i%2],score,'Pass' if score>=40 else 'Fail'])
with (p/'students.csv').open() as f: rows=list(csv.DictReader(f))
for row in rows: row['Score']=int(row['Score'])
scores=[r['Score'] for r in rows]
print('Mean:',mean(scores),'Min:',min(scores),'Max:',max(scores),'Groups:',Counter(r['Branch'] for r in rows))
clean=[r for r in rows if r['Score']>=60]
(p/'students.json').write_text(json.dumps(clean,indent=4))
root=ET.Element('students')
for row in clean:
    item=ET.SubElement(root,'student')
    for k,v in row.items(): ET.SubElement(item,k).text=str(v)
ET.indent(root); ET.ElementTree(root).write(p/'students.xml',encoding='utf-8',xml_declaration=True)
html='<html><style>table{border-collapse:collapse}td,th{border:1px solid;padding:8px}th{background:#ddd}</style><h1>Filtered students</h1><table><tr>'+''.join(f'<th>{k}</th>' for k in fields)+'</tr>'
for row in clean: html+='<tr>'+''.join(f'<td>{escape(str(row[k]))}</td>' for k in fields)+'</tr>'
(p/'students.html').write_text(html+'</table></html>')
