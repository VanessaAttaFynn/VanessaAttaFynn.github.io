# One-time: builds the first playground/entries.js from the old Unofficial page (her own words, verbatim)
import json, re
md = open('/tmp/v3d/src/unofficial.md', encoding='utf-8').read().replace('\r', '')
parts = re.split(r'^## ', md, flags=re.M)
intro = parts[0].split('\n', 2)[2].strip()          # drop the "# A Little More About Me" title + subtitle line
secs = {}
for p in parts[1:]:
    head, body = p.split('\n', 1)
    secs[head.strip()] = body.strip()
def E(**k):
    base = dict(id='', title='', summary='', categories=[], type='Essay', date='', featured=False, inProgress=False,
                image='', art={'style': 'stars', 'colors': ['#c23a2c', '#E8D2B5', '#1a0604']}, links=[], experience='', body='')
    base.update(k); return base
entries = [
 E(id='a-love-letter-to-tomorrow', title='A Love Letter to Tomorrow', summary='Solarpunk, and the future I want to help build.',
   categories=['Inspiration & Ideas'], date='2026-11-02', featured=True, art={'style': 'sun', 'colors': ['#3a7d44', '#e8c547', '#0d2b1a']},
   body=secs['A Love Letter to Tomorrow']),
 E(id='elasticloco-playground', title='ElasticLoCo Playground', summary='Tinkering with distributed neural network training.',
   categories=['AI & Machine Learning', 'Papers & Research'], type='Experiment', date='2026-11-30', featured=True,
   art={'style': 'net', 'colors': ['#c23a2c', '#E8D2B5', '#1a0604']},
   body="A small, reproducible experiment I built to get hands-on with communication-efficient distributed training.\n\nIt trains a tiny GPT-style model with DiLoCo-style training — several workers each train on their own and only sync every so often — and then swaps in learned optimizers (using PyLO) for the outer update step."),
 E(id='floodlab', title='FloodLab', summary='A browser flood sandbox, with Accra as the case study.',
   categories=['Creative Technology', 'Software Engineering'], type='Concept', date='2026-11-22', featured=True, inProgress=True,
   art={'style': 'wave', 'colors': ['#1f6fb2', '#7fd3e6', '#06121f']},
   body="An idea I'm working toward: an interactive 3D flood and physics sandbox that runs right in the browser, using urban flooding in Accra as its case study."),
 E(id='a-heart-full-of-anime', title='A Heart Full of Anime', summary='Attack on Titan, Howl\u2019s Moving Castle, and the stories that stuck with me.',
   categories=['Inspiration & Ideas'], date='2026-10-20', art={'style': 'rings', 'colors': ['#7b3fe4', '#f08bd0', '#140726']},
   body=secs['A Heart Full of Anime']),
 E(id='of-fictional-worlds-and-other-great-loves', title='Of Fictional Worlds and Other Great Loves', summary='The books and worlds I keep returning to.',
   categories=['Inspiration & Ideas'], date='2026-10-12', art={'style': 'stars', 'colors': ['#b5651d', '#f3d9a4', '#1d0f05']},
   body=secs['Of Fictional Worlds and Other Great Loves']),
 E(id='how-i-fell-in-love-with-computer-science', title='How I Fell in Love with Computer Science', summary='What if the impossible wasn\u2019t quite so impossible?',
   categories=['Inspiration & Ideas'], date='2026-09-28', art={'style': 'grid', 'colors': ['#c23a2c', '#f6a26b', '#1a0604']},
   body=secs['How I Fell in Love with Computer Science']),
 E(id='the-curious-little-researcher', title='The Curious Little Researcher', summary='Teaching smarter machines to be kinder to the planet.',
   categories=['Papers & Research', 'AI & Machine Learning'], date='2026-09-15', art={'style': 'net', 'colors': ['#4e8f6b', '#d8e8b0', '#081a10']},
   body=secs['The Curious Little Researcher']),
 E(id='the-girl-behind-the-screen', title='The Girl Behind the Screen', summary='Everything worth doing is worth doing well.',
   categories=['Inspiration & Ideas'], date='2026-09-01', art={'style': 'rings', 'colors': ['#A5A79B', '#E8D2B5', '#141210']},
   body=secs['The Girl Behind the Screen']),
 E(id='hello-stranger', title='Hello Again, Stranger', summary='For the curious souls who wandered beyond my résumé.',
   categories=['Inspiration & Ideas'], date='2026-08-25', art={'style': 'stars', 'colors': ['#c23a2c', '#E8D2B5', '#1a0604']},
   body=intro),
]
assert len(secs) == 6, secs.keys()
open('/tmp/v3d/dist/playground/entries.js', 'w', encoding='utf-8').write(
    '/* The Playground entries — written by the Playground editor. Safe to edit by hand too. */\nwindow.PLAYGROUND = ' + json.dumps(entries, ensure_ascii=False, indent=2) + ';\n')
print(len(entries), [e['id'] for e in entries])
