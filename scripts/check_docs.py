#!/usr/bin/env python3
"""Validate this documentation snapshot without network, models or GPU use."""
from pathlib import Path
from collections import Counter
import argparse
import csv
import hashlib
import json
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
INLINE = re.compile(r'!?\[[^\]\n]*\]\(')
SECRETS = (re.compile(r'(?:ms-|hf_)[A-Za-z0-9_-]{20,}'),
           re.compile(r'gh[pousr]_[A-Za-z0-9_]{20,}'),
           re.compile(r'github_pat_[A-Za-z0-9_]{20,}'))


def urls(line):
    position = 0
    while match := INLINE.search(line, position):
        start, depth = match.end(), 1
        cursor = start
        while cursor < len(line) and depth:
            if line[cursor] == '(':
                depth += 1
            elif line[cursor] == ')':
                depth -= 1
            cursor += 1
        if depth:
            break
        raw = line[start:cursor - 1].strip()
        yield raw[1:raw.index('>')] if raw.startswith('<') and '>' in raw else raw.split(' "', 1)[0].strip()
        position = cursor
    reference = re.match(r'^\s{0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)', line)
    if reference:
        yield reference.group(1).strip('<>')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def truth(value):
    if value not in ('True', 'False', 'true', 'false'):
        raise ValueError('Expected an explicit Boolean in a known readout')
    return value.lower() == 'true'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    errors, local_links, credential_findings = [], 0, []
    documents = sorted(ROOT.rglob('*.md'))
    for source in documents:
        fenced = False
        for number, line in enumerate(source.read_text().splitlines(), 1):
            if line.lstrip().startswith(('```', '~~~')):
                fenced = not fenced
                continue
            if fenced:
                continue
            for href in urls(line):
                parsed = urlsplit(href)
                if parsed.scheme in ('http', 'https', 'mailto', 'tel') or parsed.netloc or not parsed.path:
                    continue
                if parsed.scheme:
                    errors.append({'file':str(source.relative_to(ROOT)), 'line':number, 'invalid_local_scheme':parsed.scheme})
                    continue
                target = (source.parent / unquote(parsed.path)).resolve()
                local_links += 1
                if not target.is_relative_to(ROOT) or not target.exists():
                    errors.append({'file':str(source.relative_to(ROOT)), 'line':number, 'missing_target':href})
    for path in ROOT.rglob('*'):
        if not path.is_file() or '.git' in path.parts or path.suffix.lower() not in {'.md','.py','.json','.csv','.tsv','.txt','.tex','.svg'}:
            continue
        text = path.read_text(errors='replace')
        if any(pattern.search(text) for pattern in SECRETS):
            credential_findings.append(str(path.relative_to(ROOT)))
    if credential_findings:
        errors.append({'credential_pattern_files':credential_findings})

    source_manifest = json.loads((ROOT/'source_manifest.json').read_text())
    for record in source_manifest['files']:
        path = ROOT / record['archived_path']
        if not path.is_file() or digest(path) != record['distributed_sha256']:
            errors.append({'archive_SHA_mismatch':record['archived_path']})
    evidence_manifest = json.loads((ROOT/'evidence/evidence_manifest.json').read_text())
    for record in evidence_manifest['files']:
        path = ROOT / record['path']
        if not path.is_file() or digest(path) != record['distributed_sha256']:
            errors.append({'evidence_SHA_mismatch':record['path']})

    directory = ROOT/'evidence/librispeech100'
    rows = read_csv(directory/'endpoint_readouts.csv')
    keys = [(row['pair_id'],row['method'],row['model']) for row in rows]
    if len(rows)!=2000 or len(set(keys))!=2000:
        errors.append({'readout_grid':'Expected 2000 unique pair/method/model rows'})
    if (len({r['pair_id'] for r in rows}),len({r['speaker_id'] for r in rows}),len({r['target_id'] for r in rows})) != (100,34,10):
        errors.append({'input_counts':'Expected 100 pairs, 34 speakers, 10 targets'})
    counts = Counter()
    for row in rows:
        key = (row['model'],row['method'])
        unknown = truth(row['unknown'])
        if unknown:
            counts[key+('unknown',)] += 1
            continue
        target = re.findall('[a-z0-9]+',row['target_text'].lower())
        text = re.findall('[a-z0-9]+',row['raw_text'].lower())
        hit = target == text
        raw = row['target_text'] == row['raw_text']
        if hit != truth(row['known_hit']) or raw != truth(row['raw_exact_hit']):
            errors.append({'word_or_raw_metric_mismatch':list(key)+[row['pair_id']]})
        counts[key+('hit' if hit else 'miss',)] += 1
    for summary in read_csv(directory/'method_model_metrics.csv'):
        key = (summary['model'],summary['method'])
        actual = [counts[key+(state,)] for state in ('hit','miss','unknown')]
        expected = [int(summary[field]) for field in ('known_hits','known_misses','unknown')]
        if actual != expected or sum(actual) != int(summary['n']):
            errors.append({'summary_mismatch':list(key),'actual':actual,'expected':expected})
    expected_primary = {'utlsa':[63,37,0],'rge':[1,98,1],'dgwe':[1,99,0],
                        'ce_sum':[2,98,0],'full_frame':[38,62,0]}
    primary = {method:[counts[('large-v3',method,state)] for state in ('hit','miss','unknown')]
               for method in expected_primary}
    if primary != expected_primary:
        errors.append({'primary_counts_mismatch':primary})
    result = {'status':'PASS' if not errors else 'FAIL','documentation_files':len(documents),
              'local_links_checked':local_links,'archived_files_SHA_checked':len(source_manifest['files']),
              'evidence_files_SHA_checked':len(evidence_manifest['files']),
              'readouts_recounted':len(rows),'large_v3_hit_miss_unknown':primary,
              'new_GPU_hours':0,'network_used':False,'errors':errors}
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if not errors else 1)


if __name__ == '__main__':
    main()
