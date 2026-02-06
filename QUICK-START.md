# SecureCode v2.1 - Quick Start

## Browse the Dataset

```bash
cd /Users/scott/perfecxion/securecode3

# Count examples by framework
ls generation/outputs/v2-1-production-ready/ | cut -d'-' -f1-2 | sort | uniq -c | sort -rn

# View a single example (formatted)
python3 -m json.tool generation/outputs/v2-1-production-ready/express_js-injection-sql-000001.jsonl | head -50

# Check quality scores
python3 -c "
import json, glob
scores = []
for f in sorted(glob.glob('generation/outputs/v2-1-production-ready/*.jsonl')):
    scores.append(json.load(open(f)).get('quality_score', 0))
print(f'Files: {len(scores)}, Avg: {sum(scores)/len(scores):.1f}, Min: {min(scores)}, Max: {max(scores)}')
"
```

## Load for Training

```python
import json, glob

examples = []
for path in sorted(glob.glob('generation/outputs/v2-1-production-ready/*.jsonl')):
    with open(path) as f:
        examples.append(json.load(f))

# Filter by framework
express = [e for e in examples if e['id'].startswith('express_js')]
spring = [e for e in examples if e['id'].startswith('spring_boot')]

# Extract conversations for fine-tuning
training_data = []
for e in examples:
    for i in range(0, len(e['conversations']), 2):
        training_data.append({
            'instruction': e['conversations'][i].get('content', e['conversations'][i].get('value', '')),
            'response': e['conversations'][i+1].get('content', e['conversations'][i+1].get('value', '')),
            'category': e['metadata'].get('category', ''),
            'cve': e['context'].get('cve', '')
        })

print(f"Training pairs: {len(training_data)}")
```

## Run Quality Audit

```bash
python3 scripts/audit_v2_1_production_ready.py
```

## Key Files

| File | Purpose |
|------|---------|
| `README.md` | Dataset overview and getting started |
| `MODELCARD.md` | HuggingFace model card with schema and methodology |
| `QUALITY-REPORT.md` | Detailed quality audit results |
| `generation/outputs/v2-1-production-ready/` | The 219 production JSONL files |

---

**Last Updated:** February 6, 2026
