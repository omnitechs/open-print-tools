from pathlib import Path
import json
rows=json.loads(Path('projects.json').read_text())
readme=Path('README.md').read_text()
assert len({r['repository'] for r in rows})==len(rows)==10
for row in rows:
    assert 'https://github.com/omnitechs/'+row['repository']+')' in readme
    assert all(v in readme for v in row.values())
print('All ten directory entries agree with projects.json')
