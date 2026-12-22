"""Check source inventory against annotation readback. JSON on stdin, no writes."""
import json, sys, re

def norm(s):
    return re.sub(r'\s+', '', s.replace('\u00ad', '')).strip()

def check(data):
    groups = data['groups']
    if not groups:
        raise ValueError('Missing source inventory')
    report = {}
    for group in groups:
        name, total, items = group['name'], group['total'], group['items']
        if name in report or type(total) is not int or total < 1:
            raise ValueError('Invalid group or unknown total')
        missing = {}
        for n in range(1, total + 1):
            key = str(n)
            parts = items.get(key, [])
            issues = []
            if not parts:
                issues.append('missing item')
            for part in parts:
                page, source = part['page'], norm(part['source'])
                matches = [row for row in data['readback'] if row['page'] == page
                           and source and source in norm(row['text']) and row.get('id')]
                if not matches:
                    issues.append(f'p{page}: missing source span')
                elif not any(norm(r.get('translation','')) for r in matches):
                    issues.append(f'p{page}: missing translation')
            if issues:
                missing[key] = issues
        if set(items) - {str(i) for i in range(1,total+1)}:
            raise ValueError('Inventory exceeds declared count')
        report[name] = dict(complete=total-len(missing),total=total,missing=missing)
    return report

if __name__ == '__main__':
    result = check(json.load(sys.stdin))
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(int(any(x['missing'] for x in result.values())))
