#!/usr/bin/env python3
"""English edition of the Sherlos comic (sherlos-comic-en), from the Persian edition
content/sherlos-comic-fa. Names and terms are those of the English story book sherlos-en
(Sherlos Holmeck, Dr Wohn Jatson, Closed Circuit, the Parity family, Antecedent station,
Egypfrac Street …), except where the art itself shows something else: the owner's rule
(2026-12-16) is that the text follows the pictures. So here it is Leonard (a sculpture, not a
bracelet), Triominos Prison (the sign), the school bus. British spelling.

Writes, next to this file:
  lettering/spec.json      the Persian spec (same boxes, bubbles, tails) with English captions
                           and English output names scm-EE-pN-lettered-en-v1.jpg
  figures/                 unlettered panels copied from the Persian edition (the art has no
                           Persian in it), lettered ones made by
                           ../sherlos-comic-fa/lettering/letter.py --lang en --spec lettering/spec.json
  sherlos-comic-en-mbooks.md, figures.tsv, settings.json, comic-map.json
  cover/sherlos-comic-en-cover-v1.jpg   (library cover family, content/_covers/family.py)

usage: build-en.py            (then run the lettering, then importer/book-md-to-export.py)
"""
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FA = os.path.join(HERE, '..', 'sherlos-comic-fa')
HOST = 'https://mbooks.arith.land'

TITLES = {
    '00': 'Meet Detective Sherlos Holmeck and Dr Wohn Jatson',
    '01': 'Dear Leonard (The Case of the Counterfeit Sculpture)',
    '02': 'The Empty Seat (The Case of the Kidnapped Child)',
    '03': 'The Sigma Stores (The Case of the Money Laundering)',
    '04': 'The Careful Neighbour (The Case of the Domestic Violence)',
    '05': 'Antecedent Station (The Case of the False Testimony)',
    '06': 'The Sevenfold Murder (The Case of the Egyptian Fractions)',
    '07': 'Triominos Prison (The Case of the Great Escape)',
}
IDEAS = {
    '00': 'introducing the characters',
    '01': 'Eulerian graphs. In a closed path that never goes along any line twice, an even number of lines meet at every crossing point.',
    '02': 'the pigeonhole principle',
    '03': 'the inclusion–exclusion principle (the mistake of counting the same thing twice)',
    '04': 'the parity principle (the total of comings-in and goings-out must be even)',
    '05': 'propositional logic. Running away does not allow us to conclude that someone is the murderer, but not running away does allow us to conclude that they are not.',
    '06': 'the Egyptian representation of a fraction (1/4 + 1/8 for each of 8 people)',
    '07': 'tiling with trominoes (L shapes made of three squares). 16 × 16 = 256 is not a multiple of 3.',
}
S, J = 'Sherlos', 'Jatson'
# Panels whose text sits under the picture (as in the Persian edition): (speaker, text) per paragraph
PLAIN = {
    'scm-00-02a': [(S, 'The bowl of my pipe is a regular hexagon. The circle is far too repetitive!')],
    'scm-00-05a': [(S, 'Clues matter; logic matters more!')],
    'scm-01-01a': [(J, 'Where do you think a letter has come to us from, Sherlos? We mustn’t miss this exceptional opportunity to buy.')],
    'scm-01-01b': [(S, 'Right on target, Wohn! An exceptional opportunity! We have been invited to an auction of works by the much-loved artist Closed Circuit.')],
    'scm-01-02a': [(J, 'How did you manage to guess, Sherlos?')],
    'scm-01-02b': [(S, 'But for some time now you have been looking to buy a gold sculpture with a one-of-a-kind design… The artist’s method is to melt the gold and, in a single movement, without lifting the pen and without going over any line twice, create a piece that comes back to exactly where it began. It is truly amazing.')],
    'scm-01-05a': [(S, 'If this piece were Closed Circuit’s own work, every time the stroke came into a crossing point it would also go out of it once. So the comings-in and goings-out at every point must be equal; that is, every point must have an even number of lines. Here there are 7, and 7 is odd!')],
    'scm-02-02a': [(S, 'How many people does your bus seat? Was it full?')],
    'scm-02-02b': [('Driver', 'Forty-two, with me. Completely full; there wasn’t an empty seat, either on the way there or on the way back. I didn’t go into the cinema myself, mind.')],
    'scm-04-02a': [('Neighbour', 'The Parity family, 4 of them, moved into the house next door a few months ago, and just yesterday they left for good. I wrote down every coming-in and going-out at their house. By rights I should have arrived at zero, but the answer came out as 1.')],
    'scm-04-03a': [(S, 'And the algebraic sum of your numbers came to 1. Is that right?')],
    'scm-04-03b': [('Neighbour', 'Yes. Exactly. I could also hear a faint moaning from the basement.')],
    'scm-05-01a': [(J, 'I’ve told you a hundred times to open your umbrella when it’s raining!')],
    'scm-05-03a': [(S, 'The cameras recorded 4 people there; only one person ran away. What do you say to that?')],
    'scm-05-03b': [('First witness', 'I ran away, Mr Sherlos, but from my running away you cannot conclude that I am the murderer!')],
    'scm-06-02a': [(J, 'Did you find anything odd about that call, Sherlos?')],
    'scm-06-02b': [(S, 'Yes. The house number; 73 is a prime. Murderers are not usually mathematicians, but mathematicians might be murderers!')],
    'scm-06-05a': [(J, 'Sherlos, how did you work out that he’s the murderer?')],
    'scm-06-05b': [(S, 'Two pizzas cut into 4 slices make 8 quarters, and a pizza cut into 8 slices makes 8 eighths. So three pizzas were divided equally among eight people: one quarter plus one eighth for each. In mathematics this is called the Egyptian representation of a fraction. There were really eight of them, not seven.')],
    'scm-07-01a': [(J, 'Don’t you find it strange that the central prison has a Greek-sounding name? Triominos!')],
    'scm-07-01b': [(S, 'I think it has to do with the way the prison’s floor tiles are laid. All its rooms are rectangles: one side even and one side a multiple of 3.')],
    'scm-07-03a': [(S, 'Have you built new rooms as well? Whose suggestion was it?')],
    'scm-07-03b': [('Deputy governor', 'It was my own suggestion. About 2 months ago we had a refurbishment, and all the new rooms are 16 by 16 squares.')],
    'scm-07-06a': [(J, '16 × 16 is 256, and that number is not a multiple of 3! So the tiling cannot be done completely; one of the squares of the floor was left untiled, and the escape route was precisely there. And the designer of these rooms was the deputy governor himself!')],
}
# Lettered panels: the captions in the order of the Persian spec (same strips and bubbles)
LETTERED = {
    'scm-00-01a': [('', 'Before you step into the case files, you had better meet the two people who are going to cause a great deal of trouble; not for us, of course, but for the criminals. If their names feel somehow familiar, that is no accident: Sherlos is a mathematician, and mathematicians are no strangers to swapping things round. He thinks differently from most detectives, too: the others look for fingerprints; Sherlos looks for logical patterns.')],
    'scm-00-03a': [('', 'There are always a few things on his desk: a little blackboard with half-finished formulae, a few logic puzzles, a half-solved Rubik’s cube, some dice, a magnifying glass and a box of chalk. When he thinks, he does not pace; he counts.')],
    'scm-00-04a': [('', 'Dr Wohn Jatson is a doctor: friendly, sociable and, unlike Sherlos, more interested in people than in numbers. Sometimes he understands nothing of what Sherlos is saying, and asks exactly the question that is on the reader’s mind.')],
    'scm-01-03a': [('', 'They went to the auction. The piece up for sale was called Leonard. The reserve price was 5 million, and the first bidder raised it by 100,000.')],
    'scm-01-04a': [(J, 'On what grounds do you say that?'),
                   (S, 'On the grounds of graph theory. Look closely at the crossing point of the lines right at the north-east of the piece. Count the number of lines that meet at that point.')],
    'scm-01-06a': [(S, 'We had better get out of here quickly, before we are taken for a ride. Ring the police; this is a fraud worth millions.')],
    'scm-02-01a': [('', 'The lady who rushed into Sherlos’s office that day said, “My child was with the school group that had gone to the cinema right up to the last moment, but went missing just as everyone was getting off the bus. The school’s security cameras show nothing at all.”')],
    'scm-02-03a': [('', 'When they went into the cinema, Sherlos looked at the auditorium very carefully. It was a small, triangular cinema with 5 rows of seats, starting with 6 seats at the front; each row had one seat more than the row in front of it, ending with 10 seats at the back.')],
    'scm-02-04a': [(S, 'Were you in the cinema yourself, and did you watch the film?'),
                   ('Supervisor', 'You know, Mr… I was in the back row so that I could keep an eye on all the children…')],
    'scm-02-05a': [(S, 'That is impossible, madam. The name is Sherlos Holmeck. The cinema has 6+7+8+9+10, that is 40 seats, but the full bus carried 41 people, not counting the driver. That contradicts the pigeonhole principle; unless two people sat on one seat, which is impossible.')],
    'scm-03-01a': [(J, 'Have you heard what’s happened, Sherlos?'),
                   (S, 'Yes. As a rule I ought to be able to guess. For several days you have been following the news about the Sigma stores, because you pay a membership fee every month. You have probably just read the news of their bankruptcy.')],
    'scm-03-02a': [(J, 'Confound you! That’s exactly it. But how does a company with 50 branches, where every member pays a membership fee of 100,000 a month, go bankrupt?'),
                   (S, 'The Sigma accountant says each branch has at least 5,000 customers, and for 50 branches he has counted 5,000 × 50 customers. That makes 25 billion a month, which has to be paid to the members’ association.')],
    'scm-03-03a': [(S, 'If I shop at 5 branches today, how many customers does the company gain?'),
                   (J, 'Just one.'),
                   (S, 'Then why does the accountant count me as five people?')],
    'scm-03-04a': [(S, 'The accountant has deliberately made an old mistake: he has counted some people several times. That extra money never came into the company from the members’ pockets; it is exactly the money that disappears. Mathematicians have a principle for avoiding this mistake. It is called inclusion–exclusion.')],
    'scm-04-01a': [('', 'That morning a gentleman wearing rimless spectacles, a studious and logical sort of person, came into Sherlos’s office: “I have come here to uncover a great crime.”')],
    'scm-04-04a': [('', 'When they went to that house, they found that Sherlos had guessed right. Under the soil of the garden, the body of a child had been buried.')],
    'scm-04-05a': [(J, 'How did you know, Sherlos?'),
                   (S, 'Counting matters. Every coming-in must be paired with a going-out; so the total of comings-in and goings-out must be even, or, to put it another way, their difference must be zero.'),
                   (S, 'That is the parity principle. We owe the solving of this case to a careful, logical and studious neighbour.')],
    'scm-05-02a': [('', 'That day three witnesses were in court. The case concerned the murder of a young woman at Antecedent bus station. The first witness said that only he, the murderer and the victim had been there. The other two said that they had been there and had seen each other, but had not seen the first witness.')],
    'scm-05-04a': [(S, 'That is right. But since every murderer runs away, if someone does not run away, he was not the murderer. The other two witnesses did not run away; so they were not the murderer. Now count: the cameras recorded 4 people; the victim and the three witnesses.')],
    'scm-06-01a': [('', 'One night, an anonymous call: “Hello. They’ve killed them all. All 7 of them. Please, get yourselves to number 73, Egypfrac Street.”')],
    'scm-06-03a': [('', 'The stranger who had telephoned was waiting for them: “There was a party tonight, and I had told them beforehand that I couldn’t come. They had got the food and drink ready for the seven of them. When I arrived, they were all dead.”')],
    'scm-06-04a': [('', 'Sherlos glanced at the dining table. There were three pizzas on it: two cut into 4 slices and one into 8, but the plates were empty. Without a word of explanation, Sherlos snapped his handcuffs on the stranger.')],
    'scm-07-02a': [('', 'The problem that has arisen is the prisoners escaping. Up to now 8 people have escaped the same way.')],
    'scm-07-04a': [('', 'The floor tiles, as in the other rooms, were L-shaped, made of 3 squares. Sherlos said, “Then the name of Triominos Prison will have to change!”')],
    'scm-07-05a': [('', 'Sherlos lay down on the floor and brought his eye level with the surface of the room. Then suddenly he leapt towards one of the corners and pulled up a ring handle: a hidden hatch!')],
}

# image versions: a changed caption or picture gets a new file name, so no cache shows the old one
VERSION = {'scm-01-03a': 2, 'scm-01-04a': 2, 'scm-02-01a': 2, 'scm-02-03a': 2,
           'scm-02-05a': 2, 'scm-07-04a': 2, 'scm-07-05a': 2}


def main():
    spec_fa = json.load(open(os.path.join(FA, 'lettering', 'spec.json'), encoding='utf8'))
    assert set(LETTERED) == {p['anchor'] for p in spec_fa}, set(LETTERED) ^ {p['anchor'] for p in spec_fa}
    spec = []
    for p in spec_fa:
        caps = LETTERED[p['anchor']]
        assert len(caps) == len(p['captions']), p['anchor']
        q = dict(p)
        q['out'] = re.sub(r'-lettered-v\d+\.jpg$', '-lettered-en-v%d.jpg' % VERSION.get(p['anchor'], 1), p['out'])
        q['captions'] = [{'speaker': sp, 'text': t} for sp, t in caps]
        for c_fa, (sp, _) in zip(p['captions'], caps):
            assert bool(c_fa['speaker']) == bool(sp), p['anchor']
        spec.append(q)
    os.makedirs(os.path.join(HERE, 'lettering'), exist_ok=True)
    json.dump(spec, open(os.path.join(HERE, 'lettering', 'spec.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    out_of = {p['anchor']: p['out'] for p in spec}

    # the Persian figures.tsv gives every panel's anchor and image, in reading order
    rows = [r.split('\t') for r in open(os.path.join(FA, 'figures.tsv'), encoding='utf8').read().splitlines() if r.strip()]
    os.makedirs(os.path.join(HERE, 'figures'), exist_ok=True)
    fig, md = [], ['[Note for the uploader — not to be published]',
                   'English edition of the Sherlos comic (sherlos-comic-fa). Same scm-EE-PPx ids as the Persian edition. '
                   'Lettered panels: the text is in the image and its alt, so the anchor line is empty. '
                   'Names and terms as in the English story book sherlos-en, except where the pictures show otherwise (Leonard, Triominos, the sculpture, the bus). Built by build-en.py.',
                   '[End of note]', '']
    cur = None
    comic_map = json.load(open(os.path.join(FA, 'comic-map.json'), encoding='utf8'))
    case_of = {v[4:6]: k for k, v in comic_map.items()}
    plain_left = dict(PLAIN)

    def close(ee):
        a = case_of[ee]
        md.append('⟦scm-%s-99⟧*[The full story of this case in the book](%s/sherlos-en/#%s)* · *[This case in Persian](%s/sherlos-fa/#%s)*⟦/⟧'
                  % (ee, HOST, a, HOST, a))
        md.append('')

    for aid, img, _alt in rows:
        ee, pn = aid[4:6], int(aid[7:9])
        if ee != cur:
            if cur is not None:
                close(cur)
            cur = ee
            md += ['## ' + TITLES[ee], '', '⟦scm-%s-00⟧*Mathematical idea: %s*⟦/⟧' % (ee, IDEAS[ee]), '']
        alt0 = 'Panel %d of “%s”' % (pn, TITLES[ee])
        if aid in LETTERED:
            text = ' '.join((sp + ': ' if sp else '') + t for sp, t in LETTERED[aid])
            fig.append('%s\tfigures/%s\t%s: %s' % (aid, out_of[aid], alt0, text))
            md += ['⟦%s⟧⟦/⟧' % aid, '']
            continue
        src = os.path.join(FA, img)
        shutil.copy(src, os.path.join(HERE, 'figures', os.path.basename(img)))
        fig.append('%s\t%s\t%s' % (aid, img, alt0))
        for k in 'abcdefgh':
            pid = aid[:-1] + k
            if pid not in plain_left:
                break
            for sp, t in plain_left.pop(pid):
                md += ['⟦%s⟧**%s:** %s⟦/⟧' % (pid, sp, t), '']
    close(cur)
    assert not plain_left, plain_left
    open(os.path.join(HERE, 'sherlos-comic-en-mbooks.md'), 'w', encoding='utf8').write('\n'.join(md))
    open(os.path.join(HERE, 'figures.tsv'), 'w', encoding='utf8').write('\n'.join(fig) + '\n')
    json.dump(comic_map, open(os.path.join(HERE, 'comic-map.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)

    settings = {
        'title': 'The Adventures of Sherlos Holmeck: The Comic',
        'subtitle': 'with Dr Wohn Jatson',
        'authors': ['Madjid Mirzavaziri'],
        'affiliation': 'Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic)',
        'description': 'The Adventures of Sherlos Holmeck, with Dr Wohn Jatson, as a comic: eight illustrated episodes of mathematical mystery cases by Madjid Mirzavaziri. Free to read online.',
        'lang': 'en', 'direction': 'ltr', 'open': True,
        'coverInPage': True,
        'cover': 'sherlos-comic-en-cover-v1',
        'bodyFont': 'EB Garamond',
        'fonts': [
            {'name': 'EB Garamond', 'weight': 400, 'asset': 'EBGaramond-Regular'},
            {'name': 'EB Garamond', 'weight': 400, 'style': 'italic', 'asset': 'EBGaramond-Italic'},
            {'name': 'EB Garamond', 'weight': 700, 'asset': 'EBGaramond-Bold'},
            {'name': 'EB Garamond', 'weight': 700, 'style': 'italic', 'asset': 'EBGaramond-BoldItalic'},
        ],
        '_cover': 'cover/sherlos-comic-en-cover-v1.jpg',
        '_other': 'sherlos-comic-fa',
        '_otherLabel': 'This episode in Persian',
        '_figures': 'figures.tsv',
    }
    json.dump(settings, open(os.path.join(HERE, 'settings.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)

    # cover: the library family design (same colours and motif as sherlos-comic-fa)
    sys.path.insert(0, os.path.join(HERE, '..', '_covers'))
    import family
    family.BOOKS['sherlos-comic-en'] = ('en', '#ffd166', '#1f2a44', '#c8553d', 'Sherlos Holmeck', 'The Comic · with Dr Wohn Jatson',
                                        'Madjid Mirzavaziri', lambda d, *a: family.m_magnifier(d, *a, comic=True))
    os.makedirs(os.path.join(HERE, 'cover'), exist_ok=True)
    family.draw('sherlos-comic-en', os.path.join(HERE, 'cover', 'sherlos-comic-en-cover-v1.jpg'))
    print(len(fig), 'panels,', len(spec), 'lettered')


if __name__ == '__main__':
    main()
