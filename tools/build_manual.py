#!/usr/bin/env python3
"""Assemble the full written manual; no validators or music engines are run."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
import hashlib
import json
import re
import zipfile

ROOT=Path(__file__).resolve().parents[1]
ARCHIVE=ROOT/'inherited/OSTF_5.2.0_GitHub_Release.zip'
DEST=ROOT/'docs/COMPLETE_MANUAL.md'
CURRENT=['SPECIFICATION.md','GENERATIVE_MUSIC.md','EDITABILITY.md',
         'GENERATION_EXCHANGE.md','PACKAGE_AND_MIGRATION.md','CONFORMANCE.md','REFERENCES.md']
BASELINE_CHAPTERS=['SPECIFICATION.md','MUSICAL_MODEL.md','NOTATION.md','INTERCHANGE.md',
                   'AUDIO_MODEL.md','SPECIAL_TRACKS.md','MUSICXML_MAPPING.md',
                   'PACKAGE_AND_MIGRATION.md','CONFORMANCE.md','REFERENCES.md']
LINK=re.compile(r'(?<!!)\[([^\]]*)\]\(([^)]+)\)')

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def source_anchor(name):
    return 'source-docs-'+re.sub(r'[^a-z0-9]+','-',name.lower()).strip('-')

def historical_navigation(body):
    anchors=set(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)',body))
    changes=[]
    output=[]
    in_code=False
    for line in body.splitlines():
        if re.match(r'^\s*(```|~~~)',line):
            in_code=not in_code;output.append(line);continue
        if in_code:
            output.append(line);continue
        def rewrite(match):
            label,target=match.groups()
            parsed=urlsplit(target.strip('<>'))
            if parsed.scheme or parsed.netloc or (not parsed.path and parsed.fragment):
                return match.group(0)
            path=unquote(parsed.path)
            if path.startswith('../schema/'):
                return match.group(0)
            if path in BASELINE_CHAPTERS:
                anchor=source_anchor(path)
                fragment=anchor+'--'+parsed.fragment if parsed.fragment else anchor
                new='#'+(fragment if fragment in anchors else anchor)
                result='['+label+']('+new+')'
            elif path=='COMPLETE_MANUAL.md':
                new='#'+parsed.fragment if parsed.fragment in anchors else '#baseline-5-2'
                result='['+label+']('+new+')'
            else:
                member=path[3:] if path.startswith('../') else 'docs/'+path
                new='../inherited/OSTF_5.2.0_GitHub_Release.zip'
                result='['+label+']('+new+') (5.2 archive member `'+member+'`)'
            changes.append({'from':target,'to':new})
            return result
        output.append(LINK.sub(rewrite,line))
    return '\n'.join(output)+'\n',changes

def main():
    with zipfile.ZipFile(ARCHIVE) as z:
        baseline_raw=z.read('docs/COMPLETE_MANUAL.md')
    baseline,changes=historical_navigation(baseline_raw.decode('utf-8'))
    lines=[
        '# OSTF 5.3.0 — Complete integrated manual','',
        '**Official written specification · 2026-11-26 · `v5.3.0`**','',
        'This volume combines all current normative chapters with the complete adopted 5.2 manual. It preserves the retained musical and production semantics together with their older source bodies. The [Japanese implementation guide](COMPLETE_MANUAL.ja.md), [complete structural reference](PARAMETER_REFERENCE.md) and [example guide](EXAMPLES_GUIDE.md) provide complementary entry points.','',
        '## Reading authority','',
        'The exact current schemas define structure. Current 5.3 normative chapters define the new generation contracts and named version amendments. The 5.2 baseline below governs all unchanged subjects. Historical version/status/test statements in that baseline describe their original release only; they are not new 5.3 verification claims. The publisher requested this written 5.3 release without running verification.','',
        'Score 5.3, Production 0.6, Distributed 0.6, Manifest 1.3 and Plugin Context 1.3 retain their preceding musical contracts. Generative Music 1.0 and Generation Exchange 1.0 are new. The five native 5.2 profiles remain unchanged. Old Core generation metadata is not repurposed.','',
        '## Current normative chapters','',
    ]
    records=[]
    for name in CURRENT:
        anchor='current53-'+name.lower().replace('.md','').replace('_','-')
        lines.append('- ['+name+'](#'+anchor+')')
    lines+=['','- [Complete adopted 5.2 manual](#baseline-5-2)','']
    for name in CURRENT:
        raw=(ROOT/'docs'/name).read_bytes()
        anchor='current53-'+name.lower().replace('.md','').replace('_','-')
        records.append({'source':'docs/'+name,'sha256':sha(raw),'anchor':anchor})
        lines+=['','---','','<a id="'+anchor+'"></a>','## Current source: '+name,'',
                'Source: ['+name+']('+name+') · exact UTF-8 source SHA-256: `'+sha(raw)+'`.','',raw.decode('utf-8')]
    lines+=['','---','','<a id="baseline-5-2"></a>','## Complete adopted 5.2 foundation','',
            'The following body is the complete `docs/COMPLETE_MANUAL.md` from the exact preserved 5.2 archive. Its original UTF-8 SHA-256 is `'+sha(baseline_raw)+'`. It incorporates the ten 5.2 normative chapters and all fifteen earlier adopted Markdown source bodies. Wording, code examples and historical identifiers are retained; navigation to old source files is adapted.','',
            'Links to historical files that are not reproduced as standalone 5.3 files point to [the preserved 5.2 archive](../inherited/OSTF_5.2.0_GitHub_Release.zip) and name their actual member. They are not silently redirected to a different version with the same filename. Baseline schema links still target the unchanged included schema files.','',
            '<details>','<summary>Read the complete adopted 5.2 manual and earlier source bodies</summary>','',baseline,'','</details>','']
    DEST.write_text('\n'.join(lines)+'\n')
    provenance=ROOT/'docs/BASELINE_PROVENANCE.json'
    data=json.loads(provenance.read_text())
    data['manualAssembly']={
        'destination':'docs/COMPLETE_MANUAL.md','currentSourceCount':len(records),
        'currentSources':records,
        'baselineSource':{'archive':'inherited/'+ARCHIVE.name,'member':'docs/COMPLETE_MANUAL.md','sha256':sha(baseline_raw)},
        'baselineBodyPolicy':'Complete body retained; historical local Markdown navigation is version-preserving, with archive-member labels for non-standalone files.',
        'historicalNavigationChanges':changes,
        'verificationPerformed':False,
    }
    provenance.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'currentChapters':len(records),'manualBytes':DEST.stat().st_size,'baselineNavigationChanges':len(changes)}))

if __name__=='__main__':
    main()
