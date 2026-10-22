# Word error rate of every transcripts/<tool>/<clip>.txt against answer-keys/<clip>.txt.
#   pip install jiwer whisper-normalizer && python score.py
# Both sides: [speaker/time] labels and <tags> removed, cut-off words ("exist-") removed, then Whisper's English
# normalizer (lowercase, no punctuation, numbers and British/American spellings unified, um/uh dropped).
import glob, os, re
import jiwer
from whisper_normalizer.english import EnglishTextNormalizer
norm = EnglishTextNormalizer()
CLIPS = ['accented-conversation', 'meeting-4-speakers', 'speech-over-music', 'earnings-call']
def clean(t):
    t = re.sub(r'\[[^\]]*\]', ' ', t); t = re.sub(r'<[^>]*>', ' ', t)
    t = re.sub(r'\b(\w+)-(?=\s|$)', ' ', t)
    return norm(t)
rows = []
for tool in sorted(os.listdir('transcripts')):
    errs = words = 0; per = []
    for c in CLIPS:
        ref = clean(open(f'answer-keys/{c}.txt').read()); hyp = clean(open(f'transcripts/{tool}/{c}.txt').read())
        o = jiwer.process_words(ref, hyp); e = o.substitutions + o.deletions + o.insertions
        errs += e; words += len(ref.split()); per.append(f'{e / len(ref.split()) * 100:.1f}%')
    rows.append((errs / words, tool, per, errs, words))
print('tool'.ljust(20) + ''.join(c[:12].rjust(14) for c in CLIPS) + '   overall')
for wer, tool, per, e, w in sorted(rows):
    print(tool.ljust(20) + ''.join(p.rjust(14) for p in per) + f'   {wer * 100:.1f}% ({e} of {w} words)')
