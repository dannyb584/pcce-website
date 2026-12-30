#!/usr/bin/env python3
"""Put Danny's live wording back into the new design, one choice at a time.
Usage: old-wording.py SOURCE TARGET headline badge intro speak buttons   (any of the five)"""
import sys
src, out, *want = sys.argv[1:]
s = open(src, encoding='utf-8').read()
SWAPS = {
 'headline': [('<span class="hero-role">Pharmacist consulting across all aspects of primary care</span>',
               '<span class="hero-role">Where Clinical Excellence Meets Primary Care</span>')],
 'badge': [('<span class="hero-name">Danny Bartlett</span>',
            '<span class="hero-name">Pharmacist Consulting Across Primary Care · National Key Opinion Leader</span>')],
 'intro': [('Founder and managing director of Primary Care Clinical Excellence, and one of the UK’s most sought-after primary care speakers, driving',
            'Danny Bartlett is a pharmacist consulting across all aspects of primary care, founder and managing director of Primary Care Clinical Excellence, and one of the UK’s most sought-after primary care speakers — driving')],
 'speak': [('<p class="offer-line">Keynote speaker and workshop facilitator at national, regional and international events.</p>',
            '<p class="offer-line">Invited keynote speaker and workshop facilitator at 150+ national, regional and international events — reaching an estimated 20,000+ NHS clinicians.</p>')],
 'buttons': [('<li><a href="#contact">Send an enquiry</a></li>', '<li><a href="#contact">Get in touch</a></li>'),
             ('<a class="btn" href="#contact">Send an enquiry</a>', '<a class="btn" href="#contact">Work with Danny</a>'),
             ('aria-label="Send an enquiry about teaching"><span>Send an enquiry</span>', 'aria-label="Enquire about teaching"><span>Enquire</span>'),
             ('aria-label="Send an enquiry about advisory work and production"><span>Send an enquiry</span>', 'aria-label="Enquire about advisory work and production"><span>Enquire</span>')],
}
for k in want:
    for a, b in SWAPS[k]:
        assert s.count(a) == 1, (k, s.count(a), a[:60])
        s = s.replace(a, b)
if 'buttons' in want:   # the speaking section's button only
    i = s.index('Looking for a speaker'); j = s.index('>Book a meeting</a>', i)
    s = s[:j] + '>Book a call to discuss</a>' + s[j + len('>Book a meeting</a>'):]
open(out, 'w', encoding='utf-8').write(s)
