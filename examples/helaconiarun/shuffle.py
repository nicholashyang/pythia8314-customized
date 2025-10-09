import random, os
random.seed(1); tag, pre, post, events = '', [], [], []
for line in open('events.lhe').readlines():
    if line.strip().startswith('<'):
        tag = line.strip()
        if tag == '<event>':  events += ['<event>\n']; continue
        if tag == '</event>': events[-1] += '</event>\n'; continue
    if tag == '<event>': events[-1] += line
    elif len(events) == 0: pre += [line]
    else: post += [line]
random.shuffle(events); os.unlink('events.lhe')
open('events.lhe', 'w').writelines(pre + events + post)
