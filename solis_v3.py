#!/usr/bin/env python3
"""
SOLIS TRANSLATOR  --  Modern + Old Solis <-> English       [edition 3]
====================================================================

Fully deterministic and lossless: to_english(to_solis(x)) == x for any valid
input. Any English text made of valid characters can be rendered in Solis, and
any Solis text can be rendered back.

USAGE
    python solis_v3.py en2sol "The old guard walked through the dark valley."
    python solis_v3.py en2old "The old guard walked through the dark valley."
    python solis_v3.py old2en "<Old Solis text>"
    python solis_v3.py sol2en "<solis text>"
    python solis_v3.py explain "Because we survived, we remember."
    python solis_v3.py say "<solis text>"          # stress + syllables
    python solis_v3.py say --en "Do you hear me?"  # translate, then say
    python solis_v3.py lexicon [filter]            # dictionary + roots
    python solis_v3.py rules [--era modern|old]
    python solis_v3.py grammar
    python solis_v3.py selftest
    python solis_v3.py            # interactive (:en :sol :say :lex :rules :quit)
    python solis_v3.py en2sol -f in.txt -o out.txt

MODULE USE
    from solis_v3 import Solis
    s = Solis()
    s.to_solis("Hello world.")
    s.to_english(...)
    s.pronounce("valkorak")
    s.to_solis("I [[evid:direct]] saw it.")
    old = OldSolis()
    old.to_old("The old guard walked through the dark valley.")

THE RULES OF MODERN SOLIS (MSS)
-------------------------------

PART I.  SOUND AND SPELLING
===========================

1. THE GREAT SOUND SHIFT. Solis descends from English by a regular sound
   change, like Grimm's Law. Vowels rotate (a>o e>a i>e o>u u>i) and the
   consonants harden (b>g c>k d>t f>v g>d h>x j>z k>c l>r m>n n>m p>b q>j
   r>l t>p v>f x>q z>h; s, w, y hold). Vowels stay vowels and consonants stay
   consonants, so every word stays speakable.

2. THE BINDING SUFFIX. Ancient Solis had long, heavy words. Modern Solis
   keeps one fossil of that weight: every shifted word carries a 3-4 letter
   binding suffix that always ends in a hard stop (k, x, z or g). This is why
   the language sounds struck rather than spoken. After a vowel the suffix
   runs consonant-vowel-stop (-rak); after a consonant it runs vowel-
   consonant-stop (-olk). The suffix is a deterministic function of the word.

3. THE STOP LAW. Only shifted words end in a hard stop. Every old word, heavy
   word, fused word, or inflected word ends in something softer (a vowel, a
   liquid, a nasal or a fricative). So the ear can always tell a plain
   shifted word from the rest of the language: the strike is its signature.

4. FINAL CAPITALS. English capitalises the first letter. Solis capitalises
   the LAST letter: 'The' -> 'thaR', and a name ends on its capital. ALL
   CAPS stays ALL CAPS. Odd internal capitals (iPhone) are kept on the
   matching letters of the word's core; such words are never inflected.

5. SPELLING VALUES (used by the 'say' command). a=ah e=eh i=ee o=oh u=oo
   y=a clipped central vowel (like the 'i' in 'roses'). c=ts  j=zh  z=dz
   q=a back-of-throat k  x=a rough 'kh' as in 'Bach'  r=trilled  g=always
   hard  s=always hissed. The digraphs th sh ch kh zh dh gh bh are single
   sounds (dh = soft th, gh = voiced rasp, bh = breathy b). Final stops
   are UNRELEASED: the mouth closes and the sound is cut off, never puffed.

6. STRESS. Plain shifted words are stressed on the binding syllable (the
   strike): val-KOR-ak. Old words and heavy words are stressed on their
   first syllable. Prefixes and tails are never stressed, so a word keeps
   its stress however much is hung on it. Syllables are heavy: a run of
   two or more consonants splits, with the first consonant closing the
   syllable before.

PART II.  THE WORD
==================

7. THE CORE LEXICON. About 430 very common words are 'old words' that
   escaped the Sound Shift and have their own irregular forms (the = thar,
   is = esh, and so on). They never end in a stop (if 4+ letters).

8. HEAVY WORDS. Concepts that mattered to the old culture are survivors of
   Old Solis polysynthesis: they are built from ancient roots, closed
   with 'a' where two consonants would meet, and extended by 'un' if they
   would otherwise end in a stop. honor = khar (hard) + thum (weight) =
   kharathum. These are the long words of the modern language (up to 13
   letters; the longest of all are the teens and tens, up to 17). Use the 'lexicon' command to see every root.

9. IRREGULARS ARE REGULARISED. Solis has no irregular verbs or nouns. 'went'
   is simply go + PAST, 'gone' is go + PERFECT, 'men' is man + PLURAL. The
   translator keeps English's irregular spellings and gives each its
   regular Solis build, so the English can always be recovered.

10. NUMBERS. Spelled-out numbers are native Solis words and the system is
    quinary (five is the hand). 1 zul, 2 tev, 3 kro, 4 mak, 5 han. Six to
    nine are five+unit (hanazul = six), ten is two hands (tevahan), and
    the tens are unit+ten (krotevahan = thirty). Teens are ten+unit.
    Digits (0-9) are written as in English.

PART III.  GRAMMAR
==================

11. TAILS (suffixes). Solis is mostly agglutinative. English -s -ed -ing -er
    -est -ly -ness -ful -less -able -ment each have one Solis tail, glued
    after the word's binding suffix. Tails stack (walkers = walk +
    AGENT + PLURAL). The twelve tails are:
        PL    plural / habitual          -osh   / -esh
        PAST  completed action           -oth   / -eth
        PERF  perfect (strong verbs)     -ula   / -ili
        PROG  ongoing action             -ovu   / -evi
        AGT   doer / more                -ador  / -eder
        SUP   most                       -asth  / -esth
        ADV   manner                     -ush   / -ish
        STATE state of being             -umar  / -imar
        FULL  full of                    -oran  / -eran
        LESS  lacking                    -ulas  / -iles
        ABLE  able to be                 -unal  / -inel
        MENT  result of                  -amun  / -emin
    A tail never ends in a stop, so an inflected word is never mistaken for a
    plain shifted word.

12. VOWEL HARMONY. Every tail has a back form and a front form. Back vowels
    are a o u; front vowels are e i y. The tail agrees with the LAST vowel
    of the word it attaches to: 'shipur' (u) takes -osh; 'aeth' (e) takes
    -esh. When tails stack, each agrees with the one before it.

13. PREFIXES. un- = nak-, re- = rek-, dis- = dez-, mis- = mox-, over- =
    uvo-. A prefix is glued to the front of the whole word and, like the
    tails, is never stressed.

14. HOW A WORD IS ANALYSED. A word is split into stem + tails/prefixes only
    when the stem is a real word of the language (or, for -s -ed -ing, when it
    is a plausible stem of four or more letters). Otherwise the word is
    simply shifted whole. Splitting is always checked: a word is only
    inflected when the inflected form decodes back to exactly the English
    that went in.

15. FUSION. Solis hates small gaps. Frequent word groups fuse into ONE
    word: the first word loses its closing sounds and merges into the
    next (of the = ovathar, in the = inuthar, one of the = zulovathar).
    Fused groups are the other source of long words. Fusion only occurs
    when the group is written in one case style (all lower, Capitalised
    first word, or ALL CAPS) with single spaces.

16. CONTRACTIONS are fused words too: I'm, you're, he's, we've, they'll,
    I'd, don't, can't, won't and so on each have a single short form. The
    negative clitic is -nu (donu = don't). Possessive 's, 'll, 're, 've,
    'd, 'm and n't on other words keep the apostrophe, as in English, with
    a small Solis clitic (sa, la, ra, va, da, ma, ta) after it.

17. THE QUESTION PARTICLE. Every sentence that ends in '?' begins with the
    particle QA (qa). 'Do you hear me?' = 'qa dorN yuth hirur mael?'.
    Quoted speech is judged on its own: the particle goes at the start of
    the quote, not the sentence around it.

18. THE CALL PARTICLE. Every sentence that ends in '!' begins with the
    particle HO (ho): a short strike to get the listener's attention
    before the content arrives. 'Never again!' = 'ho nevar agenur!'.

19. THE CLAUSE LINKERS (SK AND SEK). Clauses are bound by the clause-linker.
    Clause-initial 'and' is SK; clause-final 'and' is SEK; 'and' in the
    middle of a clause is OND. Other joining words are the SK-family and
    start with sk-: but = skan, because = skiv, if = skef, so = skov,
    when = skem, while = skol, although = skothar, since = skinor,
    until = skuntal, unless = skonles.

20. WORD ORDER is the same as English.

PART IV.  WRITING
=================

21. PUNCTUATION AND DIGITS. . , ? ! ; : ( ) quotes, dashes etc. are
    unchanged. Hyphenated words are separate words either side of the
    hyphen.

22. WORD LENGTH. A plain shifted word is its English length + 3 (1-3
    letters) or + 4 (4+ letters). A tail adds 3-4 letters. Heavy and fused
    words run up to 13 or so (spelled-out numbers up to 17). An average English sentence lands near 7-8
    letters per word in Solis.

23. INVALID CHARACTERS (accents, emoji, non-Latin scripts...) are rejected
    with a clear error that points at the offending characters.

24. GRAMMATICAL OPERATORS. English source may carry explicit, reversible
    operators written as [[category:value]]. They become Solis clitics
    beginning with ~. Nominal/derivational operators scope over the following
    word or phrase; evidentiality, modality and aspect scope over the clause.
    Examples: I [[evid:direct]] saw the ship. / [[case:acc]] the signal.
    Decoding restores the exact operator. Unmarked English remains neutral.

25. EVIDENTIALITY. [[evid:direct]] witnessed; [[evid:sensory]] other sensory
    evidence; [[evid:reportative]] hearsay; [[evid:quotative]] cited speech;
    [[evid:inferential]] inference; [[evid:remembered]] recollection;
    [[evid:deductive|assumptive|mirative]] refine the source or surprise value.

26. MODALITY. [[modal:certain|probable|possible|doubtful]] expresses epistemic
    confidence. [[modal:necessary|obligatory|permitted|able|willing|
    counterfactual]] expresses deontic, dynamic or irrealis force. No stance is
    fabricated from plain English.

27. CASE / ALIGNMENT / TOPIC / FOCUS. [[case:nom|acc|dat|gen|loc|abl|ins|voc|
    erg|abs|com|perl|term]] records grammatical roles; [[align:accusative]],
    [[align:ergative]], [[align:active]] and [[align:split]] identify the clause's
    alignment strategy. [[topic]], [[focus]] and [[contrast]] mark prominence.

28. DERIVATION / VALENCY. [[derive:causative|inchoative|applicative|reciprocal|
    reflexive|passive|middle|antipassive|detransitivize|benefactive|malefactive|
    nominalize|verbalize|adjectivize|adverbialize]] is a
    productive operator on the next lexical host: causation, change of state,
    argument addition/shift, mutual/self-directed action, voice and category
    conversion are separately represented.

29. AKTIONSART. [[aspect:inceptive|durative|iterative|habitual|punctual|
    terminative|resultative|cessative|prospective|completive|semelfactive|
    conative|frequentative|telic|atelic|persistive|resumptive]] refines event
    shape independently of past, perfect and progressive tails.

30. PRONOUNS / DEIXIS. Lexical phrases distinguish 'we inclusive', 'we
    exclusive', singular/plural/formal 'you', and animate/inanimate/abstract
    third-person entities (e.g. 'they abstract'). [[pron:...]] can mark
    reference class. [[deixis:proximal|medial|distal|anaphoric|cataphoric]]
    tracks speaker/listener distance and discourse reference.

31. OLD SOLIS (OS, c. 1731). Old Solis is a genuinely separate register, not
    merely Modern Solis with altered spelling. It uses inherited root compounds,
    archaic function words, first-letter capitalization, its own sound shift,
    and an explicit ur- formation for later/technical loans. Its operators use
    Old Solis morphemes. The date and reconstruction are fictional in-world
    design choices, not claims about a real historical language.

32. ROUND-TRIP POLICY. Plain text, punctuation, case and operators are
    reversible. Features absent from English must be explicitly supplied; the
    translator will not invent a character's certainty, evidence source, intent
    or focus.

"""

import re
import sys
import argparse

# --------------------------------------------------------------------------
# Sound shift
# --------------------------------------------------------------------------
_VOW_FROM, _VOW_TO = "aeiou", "oaeui"
_CON_FROM, _CON_TO = "bcdfghjklmnpqrstvwxz", "gktvdxzcrnmbjlspfwqh"
_FWD_MAP = dict(zip(_VOW_FROM + _CON_FROM + "y", _VOW_TO + _CON_TO + "y"))
_INV_MAP = {v: k for k, v in _FWD_MAP.items()}
assert len(_FWD_MAP) == 26 and len(_INV_MAP) == 26, "sound shift must be a bijection"

VOWELS = set("aeiouy")
BACK_V = set("aou")
STOPS = "kxzg"
DIGRAPHS = ("th", "sh", "ch", "kh", "zh", "dh", "gh", "bh")
MAX_LEXICON_LEN = 24


def suffix_len(core_len):
    """Short words (1-3 letters) bind with 3 letters, longer words with 4."""
    return 3 if core_len <= 3 else 4


def core_len_from_total(n):
    """Inverse of core_len + suffix_len(core_len); None if n is impossible."""
    if 4 <= n <= 6:
        return n - 3
    if n >= 8:
        return n - 4
    return None


# --------------------------------------------------------------------------
# Core lexicon (old words) -- English : Solis
# --------------------------------------------------------------------------
LEXICON = {
    # articles, prepositions
    "the": "thar", "a": "aeth", "an": "aenth", "of": "ovar", "to": "tor",
    "in": "inur", "on": "onar", "at": "atur", "for": "forn", "with": "vithar",
    "from": "fromur", "by": "byra", "as": "asur", "into": "intor",
    "over": "ovrun", "about": "abothar", "than": "thanor", "or": "orn",
    "up": "upar", "out": "outar", "after": "aftar", "before": "bifor",
    "through": "thruvar", "against": "agenstor", "under": "undar",
    "between": "bitvenur", "without": "vithoutar", "within": "vithinar",
    # be / have / do / modals
    "is": "esh", "am": "emor", "are": "aroth", "was": "vash", "were": "verun",
    "be": "bael", "been": "baelun", "being": "baelen",
    "have": "havor", "has": "hasor", "had": "hadur",
    "do": "dorn", "does": "dorah", "did": "didur",
    "will": "vilor", "would": "voldur", "can": "canor", "could": "kolduth",
    "should": "shoruth", "must": "mustar", "may": "mayor", "might": "mithur",
    "cannot": "kannotur",
    # pronouns
    "i": "ira", "me": "mael", "my": "myra", "we": "vael", "us": "usor",
    "our": "ouran", "you": "yuth", "your": "yuthar", "he": "helor",
    "she": "shael", "him": "himur", "her": "herah", "his": "hisur",
    "it": "ithur", "its": "ithras", "they": "thaya", "them": "thamur",
    "their": "thayar",
    # Explicit person and animacy distinctions (longest phrase match).
    "we inclusive": "vaelinar", "we exclusive": "vaelorun",
    "you singular": "yuthenar", "you plural": "yutheshun", "you formal": "yutharol",
    "they animate": "thayanor", "they inanimate": "thayorin", "they abstract": "thayalar",
    "it animate": "ithenar", "it inanimate": "ithunor", "it abstract": "ithalar",
    # spatial and discourse demonstrative distinctions
    "this near me": "theshinar", "this near you": "theshirar",
    "that distant": "thathunar", "that yonder": "thathorar",
    "the aforementioned": "thasormar", "the following": "thasnexar",
    # demonstratives, question words
    "this": "thesh", "that": "thath", "these": "theshun", "those": "thosur",
    "what": "hvath", "who": "huru", "where": "hvar", "why": "vyth",
    "how": "howar", "which": "hvichar", "whose": "hvusor", "whom": "huvor",
    "whether": "hvethur",
    # the SK-family (clause linkers)
    "but": "skan", "because": "skiv", "if": "skef", "so": "skov",
    "when": "skem", "while": "skol", "although": "skothar", "since": "skinor",
    "until": "skuntal", "unless": "skonles",
    # adverbs / quantifiers
    "yes": "aya", "no": "nuh", "not": "nuth", "very": "vorun", "all": "olur",
    "some": "somar", "any": "enir", "more": "morun", "most": "mosth",
    "other": "othur", "only": "onlur", "also": "alsor", "just": "jusar",
    "then": "thenur", "here": "hiyar", "there": "thair", "now": "nowur",
    "never": "nevar", "always": "alvaya", "again": "agenur", "still": "stilor",
    "every": "evrun", "each": "etchur", "both": "bothur", "much": "muchar",
    "many": "manyur", "such": "suchor", "too": "tuvah", "even": "evenur",
    "either": "eythar", "neither": "neythar", "nor": "norun", "once": "vunsor",
    "twice": "tvaysor", "ever": "evar", "perhaps": "perapur",
    "maybe": "mebayor", "almost": "olmosth", "already": "olredur",
    "away": "avayor", "back": "bacor", "down": "dovnur", "off": "ofar",
    "around": "arundur", "across": "akrosur", "along": "alongor",
    "behind": "behindur", "beyond": "biyondar", "beside": "bisidur",
    "above": "abuvar", "below": "belovar", "toward": "tovardur",
    "upon": "uponar", "among": "amongur", "during": "durinur", "near": "nirar",
    "far": "farun", "inside": "insidur", "outside": "outsidur",
    "instead": "instedar", "rather": "rathur", "quite": "kvitor",
    "yet": "yetor", "soon": "sunor", "today": "todayor", "tomorrow": "tomorvun",
    "yesterday": "yestardur", "together": "togethur", "enough": "enufar",
    "less": "lesur", "least": "listar", "few": "fyuth", "little": "litlor",
    "own": "ovnar", "same": "semar", "another": "anothar", "next": "nextun",
    "well": "velor", "lot": "lotur",
    # compound pronouns
    "nothing": "nuthungar", "something": "somthungar", "anything": "enithungar",
    "everything": "evrithungar", "someone": "somvanor", "everyone": "evrivanor",
    "anyone": "enivanor", "nobody": "nubodyor", "everybody": "evribodyor",
    # clitic remnants (after an apostrophe)
    "s": "sa", "ll": "la", "re": "ra", "ve": "va", "d": "da", "m": "ma",
    "t": "ta",
    # verbs
    "go": "gorun", "come": "komar", "say": "sayar", "see": "sevar",
    "know": "nuvar", "make": "mekar", "take": "tekar", "give": "givor",
    "find": "findur", "think": "thinur", "tell": "telor", "want": "vantor",
    "need": "nedur", "feel": "filor", "live": "livor", "die": "dyur",
    "fight": "fehtor", "love": "lovar", "speak": "spekor", "walk": "valkor",
    "run": "runar", "look": "lukar", "hear": "hirur", "stand": "standur",
    "fall": "folur", "rise": "risar", "burn": "burnar", "remember": "rimembur",
    "survive": "sorvivar", "return": "riturnar", "leave": "livar",
    "hold": "holdur", "carry": "karyor", "bring": "bringur", "keep": "kipur",
    "let": "letur", "put": "putor", "get": "getur", "begin": "beginur",
    "believe": "belivor", "build": "bildur", "call": "kalur",
    "change": "chengur", "close": "klosur", "cry": "kryor", "cut": "kutur",
    "dance": "dansur", "decide": "disidur", "destroy": "distroyur",
    "draw": "drovur", "drink": "drinkur", "eat": "itur", "end": "endur",
    "enter": "entrur", "fail": "felur", "follow": "folovur",
    "forget": "forgetur", "hate": "hetur", "help": "helpur", "hide": "hidur",
    "hit": "hitur", "hunt": "huntur", "join": "joynur", "kill": "kilur",
    "learn": "lernur", "listen": "lisnur", "lose": "luzur", "meet": "mitur",
    "move": "muvur", "open": "openur", "pass": "pasur", "pay": "peyur",
    "play": "pleyur", "pull": "pulur", "push": "pushur", "reach": "richur",
    "read": "ridur", "ride": "rydur", "save": "sevur", "seek": "sikur",
    "send": "sendur", "show": "shovur", "sing": "singur", "sit": "situr",
    "sleep": "slipur", "start": "startur", "stay": "stayor", "stop": "stopur",
    "strike": "strikur", "swear": "svearur", "teach": "tichur",
    "throw": "throvur", "touch": "tuchur", "trust": "trustur", "try": "tryor",
    "turn": "turnur", "wait": "vetur", "wake": "vekur", "watch": "vachur",
    "win": "vinur", "wonder": "vondrur", "work": "vorkur", "write": "vritur",
    "yield": "yildur", "break": "brekur", "choose": "chuzur",
    "climb": "klimur", "cross": "krosur", "fly": "flyor", "grow": "grovur",
    "guide": "gidur", "lead": "lidur", "lift": "liftur", "mean": "minur",
    "pray": "preyur", "rule": "rulur", "serve": "servur", "shake": "shekur",
    "shoot": "shutur", "sail": "selur", "steal": "stilur", "swim": "svimur",
    # nouns
    "time": "timor", "day": "dayor", "night": "nythar", "world": "vorlduth",
    "people": "peplar", "man": "manur", "woman": "vomanur", "child": "kildur",
    "star": "starun", "sun": "solun", "moon": "lunor", "life": "lifor",
    "death": "dethur", "war": "varun", "peace": "pesor", "home": "homur",
    "name": "nemar", "word": "vordun", "way": "vayor", "thing": "thingur",
    "blood": "bloduth", "fire": "firun", "water": "vatar", "earth": "erthun",
    "sky": "kyrun", "king": "kingar", "ship": "shipur", "voice": "voysar",
    "heart": "hartur", "hand": "handor", "eye": "eyor",
    "father": "fathor", "mother": "mothur", "brother": "brothar",
    "sister": "sistur", "son": "sonar", "daughter": "dotur",
    "land": "landur", "sea": "seyar", "stone": "stonor", "road": "rodur",
    "door": "dorur", "wall": "valur", "house": "housar", "room": "rumor",
    "table": "tebelur", "book": "bukur", "letter": "letrur", "song": "songar",
    "price": "prisur", "debt": "detur", "bone": "bonur", "skin": "skinur",
    "face": "fesur", "head": "hedur", "arm": "armur", "leg": "legor",
    "foot": "futor", "tooth": "tuthor", "wind": "vindur", "rain": "renur",
    "snow": "snovur", "shadow": "shadovar", "dust": "dustur", "ash": "ashor",
    "glass": "glasur", "cloud": "kloudur", "tree": "trior", "grass": "grasar",
    "seed": "sidur", "bird": "birdur", "beast": "bistur", "wolf": "volfur",
    # adjectives
    "good": "gudor", "bad": "badur", "great": "gratur", "big": "bigor",
    "small": "smolur", "new": "nevun", "old": "oldur", "long": "longar",
    "strong": "stronar", "first": "firsur", "last": "lastar", "dark": "darkun",
    "light": "lithar", "free": "frilar", "alone": "alonur",
    "high": "hihor", "low": "lovur", "deep": "dipar", "wide": "vidar",
    "young": "yungar", "hard": "hardun", "soft": "softur", "cold": "koldar",
    "hot": "hotur", "warm": "varmur", "dead": "dedor", "alive": "alivor",
    "real": "rilar", "true": "truar", "false": "folsur", "empty": "emptur",
    "full": "fulor", "whole": "holur", "broken": "brokun", "silent": "silentur",
    "bright": "brithur", "fast": "fastur", "slow": "slovur", "heavy": "hevyor",
    "brave": "bravor", "afraid": "afredur", "angry": "angrur", "sad": "sadur",
    "happy": "hapyor", "proud": "proudur", "weak": "vikar", "wise": "visur",
    "safe": "sefur", "right": "rithur", "second": "sekondur", "third": "thirdur",
}

# --------------------------------------------------------------------------
# Old Solis roots, and the heavy words built from them
# --------------------------------------------------------------------------
ROOTS = {
    "khar": "hard, strong, enduring", "thum": "weight, burden, worth",
    "vor": "bind, bond, oath", "sol": "sun, star", "nuum": "void, deep nothing",
    "dhar": "road, path", "zhen": "breath, air, wind", "thor": "stone, ground",
    "gul": "blood, kin", "rak": "fire, heat", "vesh": "water, flow",
    "kel": "cold, still", "dran": "ship, vessel", "mor": "end, death",
    "ush": "beginning, birth", "tarn": "watch, guard", "keth": "voice, word",
    "bhal": "many, crowd", "zul": "one, alone", "orm": "old, before",
    "nex": "new, after", "han": "hand, make", "ril": "eye, sight",
    "sith": "mind, thought", "gor": "great, large", "tek": "fine, small",
    "dul": "dark, hidden", "lum": "bright, clear", "vak": "swift, motion",
    "brun": "high place, peak", "tul": "tool, engine", "ghan": "war, strike",
    "sel": "song, rhythm", "pesh": "calm, peace", "dov": "give, offer",
    "nir": "know, learn", "fen": "edge, border", "shar": "sharp, cut",
    "yol": "year, cycle", "ras": "wide, open", "zak": "spark, force",
    "kum": "dream, sleep", "bar": "body, flesh", "ter": "land, ground",
    "hur": "heart, core",
}

COMPOUNDS = {
    # virtues, feelings
    "honor": ["khar", "thum"], "oath": ["vor", "keth"], "shame": ["dul", "ril"],
    "pride": ["gor", "hur"], "courage": ["khar", "hur"], "fear": ["kel", "hur"],
    "anger": ["rak", "hur"], "sorrow": ["mor", "sel"], "grief": ["mor", "hur"],
    "joy": ["lum", "hur"], "hope": ["nex", "zhen"], "pain": ["shar", "hur"],
    "duty": ["vor", "thum"], "silence": ["nuum", "keth"], "truth": ["thor", "keth"],
    "lie": ["dul", "keth"], "memory": ["orm", "sith"], "dream": ["kum"],
    "mind": ["sith"], "body": ["bar"], "soul": ["hur", "zhen"],
    "spirit": ["zhen", "gul"], "god": ["sol", "gor"],
    # people and society
    "ancestor": ["orm", "gul"], "kin": ["gul"], "family": ["gul", "bhal"],
    "clan": ["gul", "vor"], "elder": ["orm", "gor"], "warrior": ["ghan", "han"],
    "soldier": ["ghan", "tarn"], "commander": ["gor", "keth"],
    "leader": ["dhar", "han"], "captain": ["dran", "keth"],
    "guardian": ["tarn", "hur"], "council": ["bhal", "sith"],
    "enemy": ["ghan", "ril"], "friend": ["vor", "han"], "traitor": ["vor", "mor"],
    "stranger": ["fen", "zul"], "sacrifice": ["dov", "mor"],
    # conflict and law
    "battle": ["ghan", "rak"], "defeat": ["ghan", "mor"], "victory": ["ghan", "ush"],
    "weapon": ["ghan", "tul"], "sword": ["shar", "khar"], "shield": ["tarn", "han"],
    "wound": ["shar", "bar"], "strength": ["khar", "bar"], "power": ["gor", "zak"],
    "law": ["vor", "thor"], "justice": ["thor", "vor", "keth"],
    "treaty": ["pesh", "vor"], "freedom": ["ras", "dhar"],
    # land and weather
    "journey": ["dhar", "yol"], "exile": ["zul", "dhar"], "storm": ["zhen", "ghan"],
    "winter": ["kel", "yol"], "summer": ["rak", "yol"], "mountain": ["brun", "thor"],
    "ocean": ["vesh", "ras"], "river": ["vesh", "dhar"], "city": ["bhal", "thor"],
    "fortress": ["tarn", "brun"], "gate": ["fen", "dhar"], "bridge": ["dhar", "vesh"],
    "border": ["fen"],
    # time and knowledge
    "dawn": ["sol", "ush"], "dusk": ["sol", "mor"], "morning": ["sol", "lum"],
    "evening": ["sol", "kel"], "year": ["yol"], "past": ["orm", "yol"],
    "future": ["nex", "yol"], "history": ["orm", "keth"], "legend": ["orm", "sel"],
    "story": ["sel", "keth"], "language": ["keth", "sith"],
    "knowledge": ["nir", "sith"], "science": ["nir", "dhar"],
    "wisdom": ["orm", "nir"], "scientist": ["nir", "ril"],
    # the sky and the machine
    "planet": ["ter", "sol"], "galaxy": ["sol", "bhal", "nuum"],
    "universe": ["gor", "nuum", "ras"], "space": ["ras", "nuum"], "void": ["nuum"],
    "orbit": ["yol", "dhar"], "gravity": ["thum", "ter"], "energy": ["zak", "vesh"],
    "radiation": ["sol", "zak"], "reactor": ["rak", "tul"], "engine": ["tul", "vak"],
    "machine": ["han", "tul"], "computer": ["sith", "tul"], "signal": ["keth", "vak"],
    "probe": ["ril", "vak"], "telescope": ["ril", "ras"],
    "atmosphere": ["zhen", "ter"], "vacuum": ["nuum", "kel"],
    "oxygen": ["zhen", "ush"], "hydrogen": ["ush", "rak"], "helium": ["sol", "tek"],
    "iron": ["thor", "khar"], "metal": ["khar", "tul"], "crystal": ["lum", "thor"],
    "ice": ["kel", "vesh"], "atom": ["tek", "thor"], "species": ["bar", "gul"],
    "homeworld": ["gul", "ter"], "colony": ["nex", "gul", "ter"],
    "starship": ["sol", "dran"], "spaceship": ["nuum", "dran"],
    "hull": ["dran", "khar"], "pilot": ["dran", "ril"], "crew": ["dran", "bhal"],
    "engineer": ["tul", "han"],
}


def build_compound(parts):
    """Join Old Solis roots: 'a' between two consonants, 'un' if it would end
    in a stop."""
    out = ""
    for p in parts:
        if out and out[-1] not in VOWELS and p[0] not in VOWELS:
            out += "a"
        out += p
    if out[-1] in STOPS:
        out += "un"
    return out


# --------------------------------------------------------------------------
# Numbers (quinary: five is the hand)
# --------------------------------------------------------------------------
def build_numbers():
    base = {"zero": "nil", "one": "zul", "two": "tev", "three": "kro",
            "four": "mak", "five": "han"}
    units = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    num = dict(base)
    for k, name in zip(range(6, 10), units[5:]):
        num[name] = build_compound(["han", base[units[k - 6]]])
    num["ten"] = build_compound(["tev", "han"])
    teens = ["eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
             "seventeen", "eighteen", "nineteen"]
    for name, u in zip(teens, units):
        num[name] = build_compound([num["ten"], num[u]])
    tens = ["twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    for name, u in zip(tens, units[1:]):
        num[name] = build_compound([num[u], num["ten"]])
    num.update({"hundred": "kalun", "thousand": "kalrun", "million": "kalmun",
                "billion": "kalbun"})
    return num


NUMBERS = build_numbers()

# --------------------------------------------------------------------------
# Irregular English forms -> (stem, tail key). Solis builds them regularly.
# --------------------------------------------------------------------------
IRREGULAR = {
    "went": ("go", "past"), "gone": ("go", "perf"), "saw": ("see", "past"),
    "seen": ("see", "perf"), "came": ("come", "past"), "took": ("take", "past"),
    "taken": ("take", "perf"), "made": ("make", "past"), "said": ("say", "past"),
    "knew": ("know", "past"), "known": ("know", "perf"), "gave": ("give", "past"),
    "given": ("give", "perf"), "found": ("find", "past"), "thought": ("think", "past"),
    "told": ("tell", "past"), "stood": ("stand", "past"), "fell": ("fall", "past"),
    "fallen": ("fall", "perf"), "rose": ("rise", "past"), "risen": ("rise", "perf"),
    "heard": ("hear", "past"), "felt": ("feel", "past"), "left": ("leave", "past"),
    "ran": ("run", "past"), "held": ("hold", "past"), "kept": ("keep", "past"),
    "began": ("begin", "past"), "begun": ("begin", "perf"),
    "brought": ("bring", "past"), "built": ("build", "past"),
    "fought": ("fight", "past"), "lost": ("lose", "past"), "met": ("meet", "past"),
    "sent": ("send", "past"), "slept": ("sleep", "past"), "spoke": ("speak", "past"),
    "spoken": ("speak", "perf"), "won": ("win", "past"), "wrote": ("write", "past"),
    "written": ("write", "perf"), "led": ("lead", "past"), "sat": ("sit", "past"),
    "swore": ("swear", "past"), "sworn": ("swear", "perf"),
    "threw": ("throw", "past"), "thrown": ("throw", "perf"), "woke": ("wake", "past"),
    "woken": ("wake", "perf"), "stole": ("steal", "past"), "stolen": ("steal", "perf"),
    "chose": ("choose", "past"), "chosen": ("choose", "perf"), "flew": ("fly", "past"),
    "flown": ("fly", "perf"), "grew": ("grow", "past"), "grown": ("grow", "perf"),
    "drew": ("draw", "past"), "drawn": ("draw", "perf"), "ate": ("eat", "past"),
    "eaten": ("eat", "perf"), "drank": ("drink", "past"), "sang": ("sing", "past"),
    "struck": ("strike", "past"), "rode": ("ride", "past"), "shook": ("shake", "past"),
    "shaken": ("shake", "perf"), "forgot": ("forget", "past"),
    "forgotten": ("forget", "perf"), "hid": ("hide", "past"), "done": ("do", "perf"),
    "men": ("man", "pl"), "women": ("woman", "pl"), "children": ("child", "pl"),
    "feet": ("foot", "pl"), "teeth": ("tooth", "pl"),
}

# --------------------------------------------------------------------------
# Morphology: tails, prefixes
# --------------------------------------------------------------------------
#          key      gloss                       back   front
SUFFIXES = [
    ("pl", "plural / habitual", "osh", "esh"),
    ("past", "completed action", "oth", "eth"),
    ("perf", "perfect (strong verbs)", "ula", "ili"),
    ("prog", "ongoing action", "ovu", "evi"),
    ("agt", "doer / more", "ador", "eder"),
    ("sup", "most", "asth", "esth"),
    ("adv", "manner", "ush", "ish"),
    ("state", "state of being", "umar", "imar"),
    ("full", "full of", "oran", "eran"),
    ("less", "lacking", "ulas", "iles"),
    ("able", "able to be", "unal", "inel"),
    ("ment", "result of", "amun", "emin"),
]
TAIL_BACK = {k: b for k, _, b, _ in SUFFIXES}
TAIL_FRONT = {k: f for k, _, _, f in SUFFIXES}
TAIL_GLOSS = {k: g for k, g, _, _ in SUFFIXES}

#          english  gloss        solis
PREFIXES = [
    ("over", "beyond", "uvo"), ("un", "reversal", "nak"),
    ("dis", "apart", "dez"), ("mis", "wrongly", "mox"),
    ("re", "again", "rek"),
]

# order in which the encoder tries tails, and which it may guess stems for
SUFFIX_ORDER = ["pl", "past", "prog", "state", "adv", "agt", "sup", "full",
                "less", "able", "ment"]
HEURISTIC_KEYS = {"pl", "past", "prog"}


def _cons_y(stem):
    return len(stem) >= 2 and stem.endswith("y") and stem[-2] not in "aeiou"


DOUBLING_STEMS = set("""
begin forget regret admit commit refer prefer occur control equip submit permit
omit compel expel patrol rebel confer incur excel propel
""".split())


def _double_ok(stem):
    """Monosyllabic consonant-vowel-consonant stems double their last letter,
    as do a few multi-syllable stems with final stress (begin, forget...)."""
    if stem in DOUBLING_STEMS:
        return True
    if len(stem) < 3:
        return False
    a, b, c = stem[-3:]
    if c in "aeiouwxy" or b not in "aeiou" or a in "aeiou":
        return False
    return len(re.findall(r"[aeiouy]+", stem)) == 1


def join_en(stem, key):
    """Regular English inflection (used both ways: encode-verify and decode)."""
    if key == "pl":
        if re.search(r"(s|x|z|ch|sh)$", stem):
            return stem + "es"
        if _cons_y(stem):
            return stem[:-1] + "ies"
        return stem + "s"
    if key in ("past", "perf"):
        if stem.endswith("e"):
            return stem + "d"
        if _cons_y(stem):
            return stem[:-1] + "ied"
        if _double_ok(stem):
            return stem + stem[-1] + "ed"
        return stem + "ed"
    if key == "prog":
        if stem.endswith("ie"):
            return stem[:-2] + "ying"
        if stem.endswith("e") and not stem.endswith(("ee", "ye", "oe")):
            return stem[:-1] + "ing"
        if _double_ok(stem):
            return stem + stem[-1] + "ing"
        return stem + "ing"
    if key == "agt":
        if stem.endswith("e"):
            return stem + "r"
        if _cons_y(stem):
            return stem[:-1] + "ier"
        if _double_ok(stem):
            return stem + stem[-1] + "er"
        return stem + "er"
    if key == "sup":
        if stem.endswith("e"):
            return stem + "st"
        if _cons_y(stem):
            return stem[:-1] + "iest"
        if _double_ok(stem):
            return stem + stem[-1] + "est"
        return stem + "est"
    if key == "adv":
        if _cons_y(stem):
            return stem[:-1] + "ily"
        if re.search(r"[^aeiou]le$", stem):
            return stem[:-1] + "y"
        return stem + "ly"
    if key == "state":
        return (stem[:-1] + "iness") if _cons_y(stem) else stem + "ness"
    if key == "full":
        return (stem[:-1] + "iful") if _cons_y(stem) else stem + "ful"
    if key == "less":
        return stem + "less"
    if key == "able":
        return (stem[:-1] if stem.endswith("e") else stem) + "able"
    if key == "ment":
        return stem + "ment"
    raise KeyError(key)


def stem_candidates(w):
    """Possible stems of an English word, longest cut first."""
    out = []
    for n in range(6, 0, -1):
        if len(w) - n < 2:
            continue
        base = w[:-n]
        if base[-1] in "cvzu" or base.endswith(("rg", "ng", "dg")):
            opts = [base + "e", base]
        else:
            opts = [base, base + "e"]
        opts.append(base + "y")
        if len(base) >= 2 and base[-1] == base[-2] and base[-1] not in "aeiou":
            opts.append(base[:-1])
        for o in opts:
            if o not in out:
                out.append(o)
    return out


FUNCTION_WORDS = set("""
the a an of to in on at for with from by as into over about than or up out after
before through against under between without within is am are was were be been
being have has had do does did will would can could should must may might cannot
i me my we us our you your he she him her his it its they them their this that
these those what who where why how which whose whom whether but because if so when
while although since until unless yes no not very all some any more most other only
also just then here there now never always again still every each both much many
such too even either neither nor once twice ever perhaps maybe almost already away
back down off around across along behind beyond beside above below toward upon among
during near far inside outside instead rather quite yet soon today tomorrow yesterday
together enough less least few little own same another next well lot nothing
something anything everything someone everyone anyone nobody everybody s ll re ve
d m t
""".split())

# English words that merely look inflected
DO_NOT_SPLIT = set("""
hundred sacred kindred hatred naked wicked beloved ragged need speed indeed seed
bleed breed feed weed bring string spring sing ring wing sting swing thing king
evening morning ceiling during darling sibling ending pudding wedding nothing
always perhaps across unless besides sometimes towards afterwards news series
species chaos ethos atlas canvas focus virus status bonus campus analysis basis
crisis this his its yes plus thus bus gas lens boss class glass grass mass pass
cross dress press stress access success process princess address mistress
business witness fortress darkness sickness illness
""".split())

_KNOWN_EXTRA = """
act add allow answer appear arrive ask attack bear beat bleed blow bury buy
capture catch charge chase claim clean command control cover create deny depart
descend desire discover drag drive drop earn escape explore fear fill fix float
force gather grant greet guard guess happen harm heal hurt imagine kick kneel
knock land laugh lean leap lock mark march mourn notice obey order pause pick
plan point pour praise prepare press promise protect prove punish question raise
rest roll rush scream search shape share shout shut sign sink slay slide smile
spend spread step stretch struggle suffer summon surround surrender tear test
thank track trade train travel trap unite use visit vow warn wash wave wear weep
whisper wish worship jump talk call crush shatter signal
calm clear cruel dear dim dry dull eager fair faint fierce final fine firm flat
fond foul frail fresh gentle glad grim hollow honest humble idle kind loud loyal
mad mild mighty noble odd pale plain poor pure quick quiet rare rich rough round
rude sharp shy sick simple smooth solid sore stern stiff strange sudden sweet
swift tall thick thin tight tired ugly vast wild
arrow army bell blade boat bottle branch breath camp chain chair circle coast
cord crown cup curse desert edge field flame flesh flower fog form fruit garden
ghost gift grave hall hill hole horn horse hunger island jewel knife lamp lane
line mask meal mercy mirror month motion mud nail nest net note page path pit
plate pond pool port prayer priest prince prison queen race rage rank reason
rock root rope sail sand scar shell shore slave smoke spear spell staff stage
stream thread throne thunder tide tool trail tribe valley veil wheel wing wood
yard
""".split()

# --------------------------------------------------------------------------
# Fused groups
# --------------------------------------------------------------------------
FUSIONS = [
    "of the", "in the", "on the", "to the", "at the", "for the", "from the",
    "with the", "by the", "into the", "through the", "of a", "in a", "to a",
    "as a", "is a", "it is", "that is", "there is", "there are", "here is",
    "i am", "i will", "i have", "we are", "you are", "they are", "we will",
    "we have", "do not", "did not", "will not", "has been", "have been",
    "had been", "would be", "will be", "to be", "out of", "as if", "such as",
    "no one", "at last", "one of the", "all of the", "a lot of",
    "thank you", "of course",
]
# hand-made long forms for a few idioms (built from roots)
FUSION_IDIOMS = {
    "thank you": ["dov", "keth"],
    "of course": ["thor", "ush"],
    "hello": ["lum", "keth"],
    "goodbye": ["dhar", "lum"],
    "farewell": ["dhar", "khar"],
}

# pronoun + verb contractions: (english, pronoun, clitic-verb)
PRONOUN_CLITICS = {
    "m": "em", "re": "or", "s": "es", "ve": "av", "ll": "il", "d": "ud",
}
PRONOUN_CONTRACTIONS = [
    ("i", ["m", "ve", "ll", "d"]), ("you", ["re", "ve", "ll", "d"]),
    ("he", ["s", "ll", "d"]), ("she", ["s", "ll", "d"]),
    ("it", ["s", "ll"]), ("we", ["re", "ve", "ll", "d"]),
    ("they", ["re", "ve", "ll", "d"]), ("that", ["s"]), ("there", ["s"]),
    ("what", ["s"]), ("who", ["s"]), ("here", ["s"]),
]
NEG_CONTRACTIONS = {
    "don't": "do", "doesn't": "does", "didn't": "did", "won't": "will",
    "can't": "can", "couldn't": "could", "wouldn't": "would",
    "shouldn't": "should", "isn't": "is", "aren't": "are", "wasn't": "was",
    "weren't": "were", "hasn't": "has", "haven't": "have", "hadn't": "had",
    "mustn't": "must",
}

# Words which "and" can turn into
AND_INITIAL, AND_FINAL, AND_MEDIAL = "sk", "sek", "ond"
Q_PARTICLE, CALL_PARTICLE = "qa", "ho"
PARTICLES = (Q_PARTICLE, CALL_PARTICLE)

# Reversible grammatical operators. These are marked with ~ so they cannot
# collide with ordinary lexical words or the legacy sound-shift decoder.
MODERN_GRAMMAR_MARKERS = {
    "evid:direct": "~dira", "evid:sensory": "~sensa",
    "evid:reportative": "~repo", "evid:quotative": "~quoth",
    "evid:inferential": "~infer", "evid:remembered": "~memra",
    "modal:certain": "~certa", "modal:probable": "~proba",
    "modal:possible": "~possa", "modal:doubtful": "~dubra",
    "modal:necessary": "~neka", "modal:obligatory": "~obliga",
    "modal:permitted": "~perma", "modal:able": "~capa",
    "modal:willing": "~vola", "modal:counterfactual": "~irrea",
    "case:nom": "~noma", "case:acc": "~acca", "case:dat": "~data",
    "case:gen": "~gena", "case:loc": "~loca", "case:abl": "~abla",
    "case:ins": "~insta", "case:voc": "~voca",
    "case:erg": "~erga", "case:abs": "~absa", "case:com": "~coma",
    "case:perl": "~perla", "case:term": "~terma",
    "align:accusative": "~alacc", "align:ergative": "~alerg",
    "align:active": "~alact", "align:split": "~alsp",
    "topic": "~topa", "focus": "~foca", "contrast": "~contra",
    "derive:causative": "~causa", "derive:inchoative": "~incho",
    "derive:applicative": "~appli", "derive:reciprocal": "~recip",
    "derive:reflexive": "~refle", "derive:passive": "~passa",
    "derive:nominalize": "~nomiz", "derive:verbalize": "~verbz",
    "derive:adjectivize": "~adjez", "derive:adverbialize": "~adver",
    "derive:middle": "~middl", "derive:antipassive": "~antip",
    "derive:detransitivize": "~detrn", "derive:benefactive": "~benef",
    "derive:malefactive": "~malef",
    "aspect:inceptive": "~incep", "aspect:durative": "~durat",
    "aspect:iterative": "~iter", "aspect:habitual": "~habit",
    "aspect:punctual": "~punc", "aspect:terminative": "~termin",
    "aspect:resultative": "~result", "aspect:cessative": "~cess",
    "aspect:prospective": "~prosp", "aspect:completive": "~complet",
    "aspect:semelfactive": "~semel", "aspect:conative": "~conat",
    "aspect:frequentative": "~frequ", "aspect:telic": "~telic",
    "aspect:atelic": "~atelic", "aspect:persistive": "~persis",
    "aspect:resumptive": "~resump",
    "evid:deductive": "~deduc", "evid:assumptive": "~assump",
    "evid:mirative": "~mirat",
    "modal:necessitative": "~necess", "modal:possibility": "~possib",
    "pron:we.inclusive": "~weinc", "pron:we.exclusive": "~weexc",
    "pron:animate": "~anim", "pron:inanimate": "~inanim",
    "pron:abstract": "~abstr", "pron:volitional": "~volit",
    "pron:nonvolitional": "~nonvol", "pron:collective": "~collect",
    "pron:individuated": "~indiv", "pron:unknown": "~unkn",
    "deixis:proximal": "~prox", "deixis:medial": "~med",
    "deixis:distal": "~dist", "deixis:anaphoric": "~anaph",
    "deixis:cataphoric": "~cataph",
}
GRAMMAR_TAG_RE = re.compile(r"\[\[([a-z][a-z0-9_.:-]*)\]\]\Z", re.I)

CLAUSE_BREAKS = set(".!?,;:—–(…[{\"“")
SENTENCE_ENDS = set(".!?…")
ALLOWED_PUNCT = set(".,?!;:'\"()[]{}-–—…’‘“”/\\&%$#@*+=<>_~^|`")

TOKEN_RE = re.compile(r"\[\[[A-Za-z][A-Za-z0-9_.:-]*\]\]|~[a-z]+|[A-Za-z]+|\d+(?:[.,]\d+)*|\s+|.", re.S)


class InvalidCharacterError(ValueError):
    pass


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------
def case_kind(w, solis=False):
    """lower / title / upper / mixed. A lone capital letter counts as title.
    English title = first letter capital; Solis title = LAST letter capital."""
    if w.islower():
        return "lower"
    if len(w) == 1:
        return "title"
    if w.isupper():
        return "upper"
    if solis:
        if w[-1].isupper() and w[:-1].islower():
            return "title"
    elif w[0].isupper() and w[1:].islower():
        return "title"
    return "mixed"


def solis_case(word, kind):
    """Apply a case kind the Solis way: title -> LAST letter capital."""
    if kind == "title":
        return word[:-1] + word[-1].upper()
    if kind == "upper":
        return word.upper()
    return word


def english_case(word, kind):
    """Apply a case kind the English way: title -> FIRST letter capital."""
    if kind == "title":
        return word[:1].upper() + word[1:]
    if kind == "upper":
        return word.upper()
    return word


def phrase_kind(words):
    """Case kind of a multi-word group, or 'mixed' if it can't be fused."""
    if all(w.islower() for w in words):
        return "lower"
    if all(w.isupper() for w in words):
        return "upper"
    if case_kind(words[0]) == "title" and all(w.islower() for w in words[1:]):
        return "title"
    return "mixed"


def shift(word):
    return "".join(_FWD_MAP[c] for c in word)


def unshift(word):
    return "".join(_INV_MAP[c] for c in word)


def binding_suffix(english_lower):
    """Deterministic 3/4-letter binding suffix ending in a hard stop."""
    h = sum((i + 1) * (ord(c) - 96) for i, c in enumerate(english_lower))
    v = "oauei"[h % 5]
    c = "rlnmvsd"[(h // 5) % 7]
    e = STOPS[(h // 35) % 4]
    v2 = "aouie"[(h // 140) % 5]
    c2 = "rnlsmdv"[(h // 700) % 7]
    core_end_vowel = _FWD_MAP[english_lower[-1]] in VOWELS
    if len(english_lower) <= 3:
        return (c + v + e) if core_end_vowel else (v + c + e)
    return (c + v + c2 + e) if core_end_vowel else (v + c + v2 + e)


def head(s):
    """A word's front, used when it fuses into the word after it."""
    if len(s) >= 6:
        return s[:-2]
    if len(s) >= 4:
        return s[:-1]
    return s


def last_vowel_is_back(s):
    for ch in reversed(s):
        if ch in VOWELS:
            return ch in BACK_V
    return True


def syllables(word):
    """Character spans of the syllables of a lowercase Solis word."""
    units = []
    pos = 0
    while pos < len(word):
        u = word[pos:pos + 2] if word[pos:pos + 2] in DIGRAPHS else word[pos]
        glide = u == "y" and pos + 1 < len(word) and word[pos + 1] in VOWELS
        units.append((pos, u[0] in VOWELS and not glide))
        pos += len(u)
    nuclei = [k for k, (_, v) in enumerate(units) if v]
    if not nuclei:
        return [(0, len(word))]
    cuts = [0]
    for a, b in zip(nuclei, nuclei[1:]):
        m = b - a - 1
        cuts.append(units[a + 1 + m // 2][0])
    cuts.append(len(word))
    return list(zip(cuts, cuts[1:]))


def first_vowel(word, start=0):
    for i in range(start, len(word)):
        if word[i] in VOWELS:
            return i
    return start


# --------------------------------------------------------------------------
# Translator
# --------------------------------------------------------------------------
class Solis:
    def __init__(self):
        fwd = dict(LEXICON)
        self.roots_of = {}
        for en, parts in COMPOUNDS.items():
            if en in fwd:
                raise AssertionError("duplicate English key: " + en)
            fwd[en] = build_compound(parts)
            self.roots_of[en] = parts
        for en, so in NUMBERS.items():
            if en in fwd:
                raise AssertionError("duplicate English key: " + en)
            fwd[en] = so
        self.fwd = fwd

        # tails / prefixes ---------------------------------------------------
        self.tail_list = []
        for key, _, back, front in SUFFIXES:
            self.tail_list += [(back, key), (front, key)]
        self.tail_list.sort(key=lambda t: (-len(t[0]), t[0]))
        tails = [t for t, _ in self.tail_list]
        for t in tails:
            if t[-1] in STOPS:
                raise AssertionError("tail ends in a stop: " + t)
            for u in tails:
                if t != u and t.endswith(u):
                    raise AssertionError("tail %s ends in tail %s" % (t, u))
        self.prefix_list = sorted([(so, en) for en, _, so in PREFIXES],
                                  key=lambda p: -len(p[0]))
        self.prefix_so = {en: so for en, _, so in PREFIXES}

        # irregular forms ----------------------------------------------------
        self.irregular_of = dict(IRREGULAR)
        for form, (stem, key) in IRREGULAR.items():
            if form in fwd:
                raise AssertionError("irregular clashes with lexicon: " + form)
            fwd[form] = self._attach(self._core(stem), key)

        # fused groups and contractions ---------------------------------------
        for ph in FUSIONS:
            words = ph.split()
            if ph in FUSION_IDIOMS:
                fwd[ph] = build_compound(FUSION_IDIOMS[ph])
            else:
                fwd[ph] = "".join(head(fwd[w]) for w in words[:-1]) + fwd[words[-1]]
        for en, roots in FUSION_IDIOMS.items():
            if en not in fwd:
                fwd[en] = build_compound(roots)
        for pron, cl in PRONOUN_CONTRACTIONS:
            for c in cl:
                fwd[pron + "'" + c] = head(fwd[pron]) + PRONOUN_CLITICS[c]
        for en, verb in NEG_CONTRACTIONS.items():
            fwd[en] = head(fwd[verb]) + "nu"
        fwd["let's"] = head(fwd["let"]) + "sa"

        # reverse table and integrity checks ------------------------------
        self.rev = {}
        for en, so in fwd.items():
            if so in self.rev:
                raise AssertionError("duplicate Solis word: %s (%s / %s)"
                                     % (so, en, self.rev[so]))
            if len(so) > MAX_LEXICON_LEN:
                raise AssertionError("lexicon word too long: %s" % so)
            if len(so) >= 4 and so[-1] in STOPS:
                raise AssertionError("lexicon word may collide with shifted words: %s" % so)
            if not so.isalpha() or not so.islower():
                raise AssertionError("lexicon word must be lowercase letters: " + so)
            self.rev[so] = en
        for so in (AND_INITIAL, AND_FINAL, AND_MEDIAL) + PARTICLES:
            if so in self.rev:
                raise AssertionError("reserved form clashes with lexicon: " + so)
        for so in (AND_INITIAL, AND_FINAL, AND_MEDIAL):
            self.rev[so] = "and"

        self.grammar_to_marker = dict(MODERN_GRAMMAR_MARKERS)
        self.marker_to_grammar = {v: k for k, v in self.grammar_to_marker.items()}
        if len(self.marker_to_grammar) != len(self.grammar_to_marker):
            raise AssertionError("duplicate Modern Solis grammar marker")

        self.phrases = {k for k in fwd if " " in k or "'" in k}
        self.max_phrase_words = max(len(re.findall(r"[a-z]+", k)) for k in self.phrases)
        self.stems = (set(k for k in fwd if k.isalpha())
                      - FUNCTION_WORDS - set(NUMBERS) - set(IRREGULAR)
                      | set(_KNOWN_EXTRA)) - FUNCTION_WORDS
        self._cache = {}

    # ---- validation / tokenising -------------------------------------
    @staticmethod
    def validate(text):
        bad = []
        for i, ch in enumerate(text):
            if ch.isspace() or ch in ALLOWED_PUNCT:
                continue
            if ch.isascii() and (ch.isalnum()):
                continue
            bad.append((i, ch))
        if bad:
            shown = ", ".join("%r at %d" % (c, i) for i, c in bad[:8])
            more = "" if len(bad) <= 8 else " (+%d more)" % (len(bad) - 8)
            raise InvalidCharacterError("Invalid character(s): %s%s" % (shown, more))

    @staticmethod
    def _tokens(text):
        return TOKEN_RE.findall(text)

    @staticmethod
    def _is_word(t):
        return t[0].isascii() and t[0].isalpha()

    @staticmethod
    def _and_position(tokens, i):
        j = i - 1
        while True:
            if j < 0:
                return "initial"
            t = tokens[j]
            if GRAMMAR_TAG_RE.fullmatch(t) or (t.startswith("~") and t[1:].isalpha()):
                j -= 1
                continue
            if t.isspace():
                if "\n" in t:
                    return "initial"
                j -= 1
                continue
            if t in CLAUSE_BREAKS:
                return "initial"
            break
        k = i + 1
        while True:
            if k >= len(tokens):
                return "final"
            t = tokens[k]
            if GRAMMAR_TAG_RE.fullmatch(t) or (t.startswith("~") and t[1:].isalpha()):
                k += 1
                continue
            if t.isspace():
                if "\n" in t:
                    return "final"
                k += 1
                continue
            if t in SENTENCE_ENDS:
                return "final"
            return "medial"

    # ---- building a word ---------------------------------------------
    def _core(self, stem):
        if stem in self.fwd:
            return self.fwd[stem]
        return shift(stem) + binding_suffix(stem)

    @staticmethod
    def _attach_to(solis, key):
        return solis + (TAIL_BACK[key] if last_vowel_is_back(solis) else TAIL_FRONT[key])

    def _attach(self, solis, key):
        return self._attach_to(solis, key)

    def _build(self, node):
        t = node[0]
        if t == "leaf":
            return self._core(node[1])
        if t == "suf":
            return self._attach(self._build(node[2]), node[1])
        return self.prefix_so[node[1]] + self._build(node[2])

    def _node_desc(self, node):
        t = node[0]
        if t == "leaf":
            return "%s (%s)" % (node[1], "lexicon" if node[1] in self.fwd else "shifted")
        if t == "suf":
            return "%s +%s" % (self._node_desc(node[2]), node[1].upper())
        return "%s- %s" % (node[1].upper(), self._node_desc(node[2]))

    # ---- English-side analysis -----------------------------------------
    @staticmethod
    def _heuristic_ok(stem, key):
        if stem in DO_NOT_SPLIT or stem in FUNCTION_WORDS:
            return False
        if not re.search(r"[aeiouy]", stem):
            return False
        return len(stem) >= (3 if key == "pl" else 4)

    def _stem_node(self, stem, depth, heur_ok):
        if stem in self.stems:
            return ("leaf", stem)
        sub = self._analyze(stem, depth + 1, False)
        if sub:
            return sub
        if heur_ok:
            return ("leaf", stem)
        return None

    def _analyze(self, w, depth=0, heur=True):
        """Split an English word into (prefix) stem (tails). None if unsplit."""
        if depth > 3 or w in DO_NOT_SPLIT or len(w) < 4:
            return None
        cands = stem_candidates(w)
        for key in SUFFIX_ORDER:
            if key == "pl" and re.search(r"(ss|us|is|ous)$", w):
                continue
            heur_ok = heur and key in HEURISTIC_KEYS
            for stem in cands:
                if len(stem) < 2 or join_en(stem, key) != w:
                    continue
                if stem in FUNCTION_WORDS or stem in DO_NOT_SPLIT and not heur_ok:
                    continue
                node = self._stem_node(stem, depth,
                                       heur_ok and self._heuristic_ok(stem, key))
                if node:
                    return ("suf", key, node)
        for en, _, _ in PREFIXES:
            if w.startswith(en) and len(w) >= len(en) + 3:
                stem = w[len(en):]
                if stem in FUNCTION_WORDS:
                    continue
                node = self._stem_node(stem, depth, False)
                if node:
                    return ("pre", en, node)
        return None

    # ---- Solis-side parse ----------------------------------------------
    def _parse(self, s, depth=0):
        """Strict parse of a lowercase Solis word -> (english, tree) or None."""
        if s in self.rev:
            return self.rev[s], ("lex", s)
        n = core_len_from_total(len(s))
        if n is not None and s[-1] in STOPS:
            eng = unshift(s[:n])
            if binding_suffix(eng) == s[n:]:
                return eng, ("plain", s, n)
        if depth >= 3:
            return None
        for tail, key in self.tail_list:
            if len(s) > len(tail) and s.endswith(tail):
                r = self._parse(s[:-len(tail)], depth + 1)
                if r:
                    return join_en(r[0], key), ("suf", key, tail, r[1])
        for pre, en in self.prefix_list:
            if len(s) > len(pre) and s.startswith(pre):
                r = self._parse(s[len(pre):], depth + 1)
                if r:
                    return en + r[0], ("pre", en, pre, r[1])
        return None

    @staticmethod
    def _tree_desc(tree):
        t = tree[0]
        if t == "lex":
            return "lexicon"
        if t == "plain":
            return "shifted"
        if t == "suf":
            return "%s +%s" % (Solis._tree_desc(tree[3]), tree[1].upper())
        return "%s- %s" % (tree[1].upper(), Solis._tree_desc(tree[3]))

    @staticmethod
    def _stress_index(tree):
        t = tree[0]
        if t == "lex":
            return first_vowel(tree[1])
        if t == "plain":
            return first_vowel(tree[1], tree[2])
        if t == "suf":
            return Solis._stress_index(tree[3])
        return len(tree[2]) + Solis._stress_index(tree[3])

    # ---- word level ---------------------------------------------------
    def _encode_lower(self, low):
        """Lowercase English word -> (lowercase Solis, description)."""
        hit = self._cache.get(low)
        if hit:
            return hit
        if low in self.fwd:
            res = (self.fwd[low], "lexicon")
        else:
            res = None
            node = self._analyze(low)
            if node:
                cand = self._build(node)
                back = self._parse(cand)
                if back and back[0] == low:
                    res = (cand, self._node_desc(node))
            if res is None:
                res = (shift(low) + binding_suffix(low), "shifted")
        self._cache[low] = res
        return res

    def _encode_word(self, w, tokens=None, idx=None):
        kind = case_kind(w)
        low = w.lower()
        if kind != "mixed":
            if low == "and" and tokens is not None:
                pos = self._and_position(tokens, idx)
                form = {"initial": AND_INITIAL, "final": AND_FINAL}.get(pos, AND_MEDIAL)
                return solis_case(form, kind), "clause-linker"
            so, how = self._encode_lower(low)
            return solis_case(so, kind), how
        core = shift(low)
        core = "".join(c.upper() if o.isupper() else c for c, o in zip(core, w))
        return core + binding_suffix(low), "shifted"

    def _decode_word(self, s):
        kind = case_kind(s, solis=True)
        low = s.lower()
        if kind != "mixed":
            r = self._parse(low)
            if r:
                return english_case(r[0], kind), self._tree_desc(r[1])
            return english_case(unshift(low), kind), "shifted (non-canonical)"
        n = core_len_from_total(len(low))
        canonical = False
        if n is not None and low[-1] in STOPS:
            eng = unshift(low[:n])
            canonical = binding_suffix(eng) == low[n:]
        if not canonical:
            n = len(low)
            eng = unshift(low)
        eng = "".join(c.upper() if o.isupper() else c for c, o in zip(eng, s[:n]))
        return eng, ("shifted" if canonical else "shifted (non-canonical)")

    # ---- phrases -----------------------------------------------------
    def _match_phrase(self, tokens, i):
        """Longest fused group starting at token i -> (end, key, kind) or None."""
        ends = []
        k = i
        words = 1
        while words < self.max_phrase_words and k + 2 < len(tokens):
            sep, nxt = tokens[k + 1], tokens[k + 2]
            if sep not in (" ", "'") or not self._is_word(nxt):
                break
            k += 2
            words += 1
            ends.append(k + 1)
        for end in reversed(ends):
            key = "".join(tokens[i:end]).lower()
            if key in self.phrases:
                kind = phrase_kind(tokens[i:end:2])
                if kind != "mixed":
                    return end, key, kind
        return None

    # ---- sentence particles --------------------------------------------
    @staticmethod
    def _particle_plan(tokens):
        """Map token index -> particle to insert before it."""
        plan = {}
        start = None
        pending = True
        stack = []
        for i, t in enumerate(tokens):
            if t.isspace():
                if "\n" in t:
                    start, pending = None, True
                continue
            if pending and (GRAMMAR_TAG_RE.fullmatch(t) or (t.startswith("~") and t[1:].isalpha())):
                if start is None:
                    start = i
                continue
            c = t[0]
            if c.isascii() and c.isalnum():
                if pending:
                    start, pending = i, False
                continue
            if t in SENTENCE_ENDS:
                if start is not None:
                    if t == "?":
                        plan[start] = Q_PARTICLE
                    elif t == "!":
                        plan[start] = CALL_PARTICLE
                start, pending = None, True
                continue
            if t == "”" or (t == '"' and stack and stack[-1][0] == '"'):
                if stack:
                    _, start, pending = stack.pop()
                continue
            if t == "“" or t == '"':
                stack.append((t, start, pending))
                start, pending = None, True
        return plan

    # ---- text level ---------------------------------------------------
    def _translate(self, text, direction, trace=None):
        self.validate(text)
        tokens = self._tokens(text)
        out = []
        if direction == "en2sol":
            plan = self._particle_plan(tokens)
            i = 0
            while i < len(tokens):
                if i in plan:
                    out.append(plan[i] + " ")
                    if trace is not None:
                        trace.append(("(sentence)", plan[i],
                                      "question particle" if plan[i] == Q_PARTICLE
                                      else "call particle"))
                t = tokens[i]
                tag_match = GRAMMAR_TAG_RE.fullmatch(t)
                if tag_match:
                    tag = tag_match.group(1).lower()
                    if tag not in self.grammar_to_marker:
                        raise ValueError("Unknown Solis grammar operator [[%s]]" % tag)
                    marker = self.grammar_to_marker[tag]
                    if trace is not None:
                        trace.append((t, marker, "grammatical operator: " + tag))
                    out.append(marker)
                elif t.startswith("~") and t in self.marker_to_grammar:
                    out.append(t)
                elif self._is_word(t):
                    m = self._match_phrase(tokens, i)
                    if m:
                        end, key, kind = m
                        r = solis_case(self.fwd[key], kind)
                        if trace is not None:
                            trace.append(("".join(tokens[i:end]), r, "fused group"))
                        out.append(r)
                        i = end
                        continue
                    r, how = self._encode_word(t, tokens, i)
                    if trace is not None:
                        trace.append((t, r, how))
                    out.append(r)
                else:
                    out.append(t)
                i += 1
            return "".join(out)
        i = 0
        while i < len(tokens):
            t = tokens[i]
            if t in self.marker_to_grammar:
                tag = self.marker_to_grammar[t]
                restored = "[[%s]]" % tag
                out.append(restored)
                if trace is not None:
                    trace.append((t, restored, "grammatical operator: " + tag))
            elif self._is_word(t):
                if t in PARTICLES:
                    if trace is not None:
                        trace.append((t, "(dropped)", "particle"))
                    if i + 1 < len(tokens) and tokens[i + 1].isspace():
                        rest = tokens[i + 1][1:]
                        if rest:
                            out.append(rest)
                        i += 1
                    i += 1
                    continue
                r, how = self._decode_word(t)
                if trace is not None:
                    trace.append((t, r, how))
                out.append(r)
            else:
                out.append(t)
            i += 1
        return "".join(out)

    def to_solis(self, text):
        return self._translate(text, "en2sol")

    def to_english(self, text):
        return self._translate(text, "sol2en")

    def explain(self, text, direction="en2sol"):
        trace = []
        result = self._translate(text, direction, trace)
        return result, trace

    # ---- pronunciation -------------------------------------------------
    def pronounce(self, solis_word):
        """Syllables with the stressed one in capitals: val-KOR-ak."""
        low = solis_word.lower()
        if low in PARTICLES:
            return low
        r = self._parse(low)
        if r:
            si = self._stress_index(r[1])
        else:
            si = first_vowel(low)
        spans = syllables(low)
        if len(spans) == 1:
            return low
        parts = []
        for a, b in spans:
            seg = low[a:b]
            parts.append(seg.upper() if a <= si < b else seg)
        return "-".join(parts)

    def say(self, solis_text):
        self.validate(solis_text)
        out = []
        for t in self._tokens(solis_text):
            out.append(self.pronounce(t) if self._is_word(t) else t)
        return "".join(out)

    @staticmethod
    def stats(solis_text):
        words = re.findall(r"[A-Za-z]+", solis_text)
        if not words:
            return {"words": 0, "avg": 0.0, "max": 0}
        lens = [len(w) for w in words]
        return {"words": len(words), "avg": sum(lens) / len(lens), "max": max(lens)}

    # ---- dictionary listing --------------------------------------------
    def lexicon_rows(self, filt=None):
        rows = []
        for en in sorted(self.fwd):
            so = self.fwd[en]
            if en in self.roots_of:
                note = " + ".join("%s '%s'" % (r, ROOTS[r].split(",")[0])
                                  for r in self.roots_of[en])
            elif en in IRREGULAR:
                st, key = IRREGULAR[en]
                note = "%s +%s" % (st, key.upper())
            elif en in self.phrases:
                note = "fused"
            elif en in NUMBERS:
                note = "number"
            else:
                note = ""
            if filt and filt.lower() not in en and filt.lower() not in so:
                continue
            rows.append((en, so, note))
        return rows


# --------------------------------------------------------------------------
# Old Solis (OS, in-world c. 1731)
# --------------------------------------------------------------------------

OLD_SOLIS_RULES = r"""
OLD SOLIS (OS) -- c. 1731
=========================

1. REGISTER. Old Solis is the ancestral, root-heavy register. It prefers
   inherited compounds and short grammatical particles. Modern Solis is the
   later descendant and has a different sound shift and word-final stress.

2. SOUND CHANGE. Old loan formations use a separate, bijective sound shift:
   vowels rotate a>u, e>o, i>a, o>e, u>i; consonants undergo a fixed reversal
   within the native consonant series. The form is wrapped in ur- plus an
   ancient -am/-av-style checksum ending. This is a productive loanword
   formation, not an English spelling cipher exposed as a native root.

3. INHERITED ROOTS. Old Solis uses the root inventory printed by `lexicon`,
   including khar (strength/endurance), thum (weight/worth), vor (bond/oath),
   sol (sun/star), nuum (void), dhar (road), zhen (breath/wind), thor (stone),
   gul (blood/kin), rak (fire), vesh (water), kel (cold), dran (vessel), mor
   (death/end), ush (beginning), tarn (guard), keth (voice/word), orm (old),
   nex (new), sith (mind), lum (light), vak (motion), and many others.

4. COMPOUNDING. Compounds join semantic roots in inherited order. An `a` is
   inserted between adjacent consonants; `un` repairs a final stop. Thus a
   compound is not translated by replacing each English word independently.

5. MORPHOLOGY. Number, past, perfect, progressive, agent, superlative,
   adverbial, state, fullness, privation, ability and result tails are retained
   in an older allomorphic set. They obey vowel harmony. Prefixes mark reversal,
   repetition, separation, misdirection and excess.

6. WORD ORDER AND CASE. Old Solis permits poetic reordering. The default
   translator keeps English order for reversibility; explicit case operators
   (~zul nominative, ~han accusative, ~dov dative, and so on) identify roles.

7. EVIDENCE AND MODALITY. Ancient evidential morphemes distinguish sight
   (ril), other sensation (zhen), report/voice (keth), inference (sith), and
   memory (orm). Modal roots distinguish certainty (khar), possibility (tek),
   necessity/obligation (vor/thum), permission (pesh), and counterfactual void
   (nuum). They are emitted with a ~ clitic boundary to avoid lexical ambiguity.

8. CAPITALIZATION. Old Solis uses first-letter capitalization, like the
   English transcription convention, rather than Modern Solis final capitals.

9. LOANS. Unlisted names and technical vocabulary are marked by ur-. This is
   especially appropriate for 1731 speakers encountering later concepts such
   as reactors, neural systems, and spacecraft. Native compounds should be
   preferred where the root inventory supports the concept.

10. CHRONOLOGY. The year 1731 and all reconstructions here are in-world design
    choices for the Solis setting; they are not historical claims about any
    real language.
"""

OLD_LEXICON = {
    # Function words and conjunctions.
    "the": "an", "a": "un", "an": "una", "of": "oth", "to": "va",
    "in": "kel", "on": "kar", "at": "esh", "for": "av", "with": "veth",
    "from": "or", "by": "ka", "into": "kela", "through": "dharun",
    "under": "thoren", "over": "solen", "without": "nuva", "between": "fenor",
    "and": "akh", "but": "ath", "because": "sithar", "if": "nekh",
    "when": "kem", "while": "kethar", "although": "dular", "until": "morun",
    "unless": "nexar", "or": "eshun", "not": "nu", "no": "nei", "yes": "ae",
    # Copula / auxiliaries / modals.
    "is": "es", "am": "em", "are": "ar", "was": "ash", "were": "er",
    "be": "bai", "been": "barun", "being": "baren", "have": "hav",
    "has": "has", "had": "had", "do": "dor", "does": "dora", "did": "doth",
    "will": "vil", "would": "vold", "can": "kan", "could": "kold",
    "should": "shor", "must": "must", "may": "mei", "might": "mith",
    # Pronouns: basic forms are intentionally underspecified where English is.
    "i": "na", "me": "nam", "my": "nar", "we": "van", "us": "vam",
    "our": "var", "you": "tha", "your": "than", "he": "hal", "she": "shal",
    "him": "ham", "her": "har", "his": "hasu", "it": "ith", "its": "ithar",
    "they": "thal", "them": "tham", "their": "thalan",
    "we inclusive": "vanor", "we exclusive": "vanul",
    "you singular": "thanor", "you plural": "thaval", "you formal": "thakhar",
    "they animate": "thalen", "they inanimate": "thalun", "they abstract": "thalar",
    "it animate": "ithen", "it inanimate": "ithun", "it abstract": "ithal",
    # Demonstratives, interrogatives and deixis.
    "this": "esa", "that": "otha", "these": "eshen", "those": "othen",
    "this near me": "eshinar", "this near you": "eshirar",
    "that distant": "othunar", "that yonder": "othorar",
    "the aforementioned": "ormetha", "the following": "nexetha",
    "here": "hir", "there": "thur", "now": "nur", "then": "thener",
    "who": "hur", "whom": "hamur", "whose": "hurar", "what": "vat",
    "where": "vhar", "when": "kem", "why": "vekh", "how": "hov",
    "which": "vethar", "whose": "hurar",
    # Useful discourse words.
    "all": "bhal", "some": "som", "any": "enir", "every": "evrun",
    "each": "eth", "both": "buth", "more": "mor", "most": "morth",
    "many": "bhalen", "few": "tekun", "one": "zul", "two": "tev",
    "three": "kro", "four": "mak", "five": "han", "zero": "nil",
    "old": "orm", "new": "nex", "great": "gor", "small": "tek",
    "dark": "dul", "bright": "lum", "fast": "vak", "strong": "khar",
    "true": "thorak", "false": "dulak", "good": "pesh", "bad": "ghan",
    "alone": "zulun", "alive": "ushar", "dead": "moran",
}

OLD_SUFFIXES = {
    "pl": ("ash", "esh"), "past": ("oth", "eth"),
    "perf": ("ael", "iel"), "prog": ("uva", "evi"),
    "agt": ("athor", "ethir"), "sup": ("asht", "esht"),
    "adv": ("ush", "ish"), "state": ("umar", "imar"),
    "full": ("oran", "eran"), "less": ("ulas", "iles"),
    "able": ("unal", "inel"), "ment": ("amun", "emin"),
}
OLD_PREFIXES = {"over": "khor", "un": "nakh", "dis": "zeth",
                "mis": "morth", "re": "urak"}
OLD_GRAMMAR_MARKERS = {
    "evid:direct": "~ril", "evid:sensory": "~zhen",
    "evid:reportative": "~keth", "evid:quotative": "~kethun",
    "evid:inferential": "~sith", "evid:remembered": "~orm",
    "modal:certain": "~khar", "modal:probable": "~nex",
    "modal:possible": "~tek", "modal:doubtful": "~dul",
    "modal:necessary": "~vor", "modal:obligatory": "~thum",
    "modal:permitted": "~pesh", "modal:able": "~vak",
    "modal:willing": "~hur", "modal:counterfactual": "~nuum",
    "case:nom": "~zul", "case:acc": "~han", "case:dat": "~dov",
    "case:gen": "~gul", "case:loc": "~ter", "case:abl": "~fen",
    "case:ins": "~tul", "case:voc": "~sol",
    "case:erg": "~ghan", "case:abs": "~eshun", "case:com": "~veshun",
    "case:perl": "~dharev", "case:term": "~fenar",
    "align:accusative": "~vorak", "align:ergative": "~ghanun",
    "align:active": "~vakth", "align:split": "~sitharun",
    "topic": "~ormu", "focus": "~goran", "contrast": "~sharan",
    "derive:causative": "~ghanak", "derive:inchoative": "~ushar",
    "derive:applicative": "~veshir", "derive:reciprocal": "~vorun",
    "derive:reflexive": "~hurun", "derive:passive": "~thoran",
    "derive:nominalize": "~kethar", "derive:verbalize": "~vakir",
    "derive:adjectivize": "~lumor", "derive:adverbialize": "~zhenush",
    "derive:middle": "~thorar", "derive:antipassive": "~ghaneth",
    "derive:detransitivize": "~kelar", "derive:benefactive": "~dovan",
    "derive:malefactive": "~ghanorun",
    "aspect:inceptive": "~ush", "aspect:durative": "~zhenun",
    "aspect:iterative": "~yolar", "aspect:habitual": "~hanun",
    "aspect:punctual": "~tekun", "aspect:terminative": "~mor",
    "aspect:resultative": "~thumar", "aspect:cessative": "~fenun",
    "aspect:prospective": "~nexor", "aspect:completive": "~kharun",
    "aspect:semelfactive": "~tekor", "aspect:conative": "~vakun",
    "aspect:frequentative": "~bhalor", "aspect:telic": "~dharor",
    "aspect:atelic": "~dharun", "aspect:persistive": "~zhenor",
    "aspect:resumptive": "~ushun",
    "evid:deductive": "~sithor", "evid:assumptive": "~sithum",
    "evid:mirative": "~lumeth",
    "modal:necessitative": "~thumeth", "modal:possibility": "~tekorun",
    "pron:we.inclusive": "~vanor", "pron:we.exclusive": "~vanul",
    "pron:animate": "~baran", "pron:inanimate": "~terun",
    "pron:abstract": "~sithun", "pron:volitional": "~ghanor",
    "pron:nonvolitional": "~kelun", "pron:collective": "~bhalun",
    "pron:individuated": "~tekunor", "pron:unknown": "~nuumar",
    "deixis:proximal": "~eshin", "deixis:medial": "~tharin",
    "deixis:distal": "~othun", "deixis:anaphoric": "~ormun",
    "deixis:cataphoric": "~nexun",
}

OLD_QUESTION_PARTICLE = "ael"
OLD_CALL_PARTICLE = "haro"
OLD_AND_INITIAL, OLD_AND_FINAL, OLD_AND_MEDIAL = "akh", "akhun", "akha"
OLD_VOW_FROM, OLD_VOW_TO = "aeiou", "uoaei"
OLD_CON_FROM = "bcdfghjklmnpqrstvwxz"
OLD_CON_TO = OLD_CON_FROM[::-1]
OLD_SHIFT = dict(zip(OLD_VOW_FROM + OLD_CON_FROM + "y",
                     OLD_VOW_TO + OLD_CON_TO + "y"))
OLD_UNSHIFT = {v: k for k, v in OLD_SHIFT.items()}
OLD_TAILS = [(tail, key) for key, pair in OLD_SUFFIXES.items() for tail in pair]
OLD_TAILS.sort(key=lambda x: (-len(x[0]), x[0]))


def old_shift(word):
    return "".join(OLD_SHIFT[c] for c in word)


def old_unshift(word):
    return "".join(OLD_UNSHIFT[c] for c in word)


def old_binding_suffix(word):
    """A soft-final 3/4-letter checksum for productive Old Solis loan stems."""
    h = sum((i + 1) * (ord(c) - 96) for i, c in enumerate(word))
    cons = "rlnmvsd"
    if len(word) <= 3:
        return "a" + cons[h % len(cons)] + "m"
    return "a" + cons[h % len(cons)] + "u" + "m"


def old_loan(word):
    return "ur" + old_shift(word) + old_binding_suffix(word)


def old_case_kind(word):
    if word.islower():
        return "lower"
    if len(word) == 1:
        return "title"
    if word.isupper():
        return "upper"
    if word[0].isupper() and word[1:].islower():
        return "title"
    return "mixed"


def old_case(word, kind):
    if kind == "title":
        return word[:1].upper() + word[1:]
    if kind == "upper":
        return word.upper()
    return word


class OldSolis:
    """Independent c.1731 register, with a reversible English interface."""

    def __init__(self):
        self.grammar_to_marker = dict(OLD_GRAMMAR_MARKERS)
        self.marker_to_grammar = {v: k for k, v in self.grammar_to_marker.items()}
        if len(self.marker_to_grammar) != len(self.grammar_to_marker):
            raise AssertionError("duplicate Old Solis grammar marker")
        self.fwd = dict(OLD_LEXICON)
        for en, parts in COMPOUNDS.items():
            if en not in self.fwd:
                self.fwd[en] = build_compound(parts)
        for en, form in NUMBERS.items():
            self.fwd.setdefault(en, form)
        # Old compound and function-word fusion. The inherited phrase itself is
        # a single lexical entry, so decoding never has to guess its boundaries.
        for phrase in FUSIONS:
            words = phrase.split()
            if phrase in FUSION_IDIOMS:
                self.fwd[phrase] = build_compound(FUSION_IDIOMS[phrase])
            elif all(w in self.fwd for w in words):
                self.fwd[phrase] = "".join(head(self.fwd[w]) for w in words[:-1]) + self.fwd[words[-1]]
        # A few inherited fusions need distinct allomorphs to avoid homophony.
        self.fwd.update({"is a": "esuna", "of a": "othuna",
                         "into the": "keldana", "they are": "thalara"})
        self.rev = {}
        for en, so in list(self.fwd.items()):
            if so in self.rev and self.rev[so] != en:
                # Never allow a many-to-one Old form: keep the first lexicalized
                # sense and let the colliding English item use the ur- loan rule.
                self.fwd.pop(en, None)
                continue
            self.rev[so] = en
        self.phrases = {k for k in self.fwd if " " in k or "'" in k}
        self.max_phrase_words = max([1] + [len(re.findall(r"[a-z]+", k)) for k in self.phrases])
        self.stems = (set(k for k in self.fwd if k.isalpha()) | set(_KNOWN_EXTRA)
                      | {k for k in LEXICON if k.isalpha()})
        self.tail_list = OLD_TAILS
        self.prefix_list = sorted([(v, k) for k, v in OLD_PREFIXES.items()], key=lambda x: -len(x[0]))
        self._cache = {}

    @staticmethod
    def validate(text):
        Solis.validate(text)

    @staticmethod
    def _tokens(text):
        return TOKEN_RE.findall(text)

    @staticmethod
    def _is_word(token):
        return Solis._is_word(token)

    def _core(self, stem):
        return self.fwd.get(stem, old_loan(stem))

    def _attach(self, form, key):
        back, front = OLD_SUFFIXES[key]
        return form + (back if last_vowel_is_back(form) else front)

    def _encode_lower(self, low, depth=0):
        hit = self._cache.get(low)
        if hit:
            return hit
        if low in self.fwd:
            result = (self.fwd[low], "Old Solis inherited lexeme/root compound")
        else:
            result = None
            if low in IRREGULAR:
                stem, key = IRREGULAR[low]
                cand = self._attach(self._core(stem), key)
                parsed = self._parse(cand)
                if parsed == low:
                    result = (cand, "Old Solis " + key + " allomorph")
            if result is None and depth < 2:
                for key in SUFFIX_ORDER:
                    for stem in stem_candidates(low):
                        if len(stem) < 2 or join_en(stem, key) != low:
                            continue
                        if stem not in self.stems and stem not in self.fwd:
                            continue
                        cand = self._attach(self._encode_lower(stem, depth + 1)[0], key)
                        if self._parse(cand) == low:
                            result = (cand, "Old Solis stem + " + key.upper())
                            break
                    if result:
                        break
            if result is None and depth < 2:
                for prefix, old_prefix in sorted(OLD_PREFIXES.items(), key=lambda item: -len(item[0])):
                    if low.startswith(prefix) and len(low) >= len(prefix) + 3:
                        stem = low[len(prefix):]
                        if stem in self.stems or stem in self.fwd:
                            cand = old_prefix + self._encode_lower(stem, depth + 1)[0]
                            if self._parse(cand) == low:
                                result = (cand, "Old Solis " + prefix.upper() + " prefix")
                                break
            if result is None:
                result = (old_loan(low), "Old Solis marked loan")
        self._cache[low] = result
        return result

    def _fallback_parse(self, form):
        if not form.startswith("ur"):
            return None
        body = form[2:]
        for n_suffix in (3, 4):
            if len(body) <= n_suffix:
                continue
            core, suffix = body[:-n_suffix], body[-n_suffix:]
            eng = old_unshift(core)
            if old_binding_suffix(eng) == suffix:
                if (len(eng) <= 3 and n_suffix == 3) or (len(eng) > 3 and n_suffix == 4):
                    return eng
        return None

    def _parse(self, form, depth=0):
        if form in self.rev:
            return self.rev[form]
        fallback = self._fallback_parse(form)
        if fallback is not None:
            return fallback
        if depth >= 3:
            return None
        for tail, key in self.tail_list:
            if len(form) > len(tail) and form.endswith(tail):
                base = self._parse(form[:-len(tail)], depth + 1)
                if base:
                    return join_en(base, key)
        for prefix, english in self.prefix_list:
            if form.startswith(prefix) and len(form) > len(prefix):
                base = self._parse(form[len(prefix):], depth + 1)
                if base:
                    return english + base
        return None

    def _encode_word(self, word, tokens=None, idx=None):
        kind = old_case_kind(word)
        low = word.lower()
        if kind == "mixed":
            # Preserve arbitrary internal capitals exactly by using the
            # one-character-per-letter loan core, rather than a dictionary form.
            raw = old_loan(low)
            chars = list(raw)
            for j, ch in enumerate(word):
                if ch.isupper():
                    chars[2 + j] = chars[2 + j].upper()
            return "".join(chars), "Old Solis mixed-case loan"
        if low == "and" and tokens is not None:
            pos = Solis._and_position(tokens, idx)
            form = {"initial": OLD_AND_INITIAL, "final": OLD_AND_FINAL}.get(pos, OLD_AND_MEDIAL)
            return old_case(form, kind), "Old Solis clause linker"
        form, how = self._encode_lower(low)
        return old_case(form, kind), how

    def _decode_word(self, word):
        kind = old_case_kind(word)
        low = word.lower()
        if kind == "mixed":
            decoded = self._fallback_parse(low)
            if decoded is None:
                # Non-loan mixed forms are kept recoverable through a direct
                # character-by-character inverse of the Old sound shift.
                decoded = old_unshift(low[2:]) if low.startswith("ur") else old_unshift(low)
            mask_start = 2 if low.startswith("ur") else 0
            chars = list(decoded)
            for j in range(min(len(chars), len(word) - mask_start)):
                if word[mask_start + j].isupper():
                    chars[j] = chars[j].upper()
            return "".join(chars), "Old Solis mixed-case decode"
        result = self._parse(low)
        if result is None:
            result = old_unshift(low)
            how = "Old Solis non-canonical inverse"
        else:
            how = "Old Solis lexical/morphological parse"
        return old_case(result, kind), how

    def _match_phrase(self, tokens, i):
        return Solis._match_phrase(self, tokens, i)

    def _translate(self, text, direction, trace=None):
        self.validate(text)
        tokens = self._tokens(text)
        out = []
        if direction in ("en2old", "en2sol"):
            plan = Solis._particle_plan(tokens)
            i = 0
            while i < len(tokens):
                if i in plan:
                    particle = OLD_QUESTION_PARTICLE if plan[i] == Q_PARTICLE else OLD_CALL_PARTICLE
                    out.append(particle + " ")
                    if trace is not None:
                        trace.append(("(sentence)", particle, "Old Solis sentence particle"))
                token = tokens[i]
                tag_match = GRAMMAR_TAG_RE.fullmatch(token)
                if tag_match:
                    tag = tag_match.group(1).lower()
                    if tag not in self.grammar_to_marker:
                        raise ValueError("Unknown Old Solis grammar operator [[%s]]" % tag)
                    marker = self.grammar_to_marker[tag]
                    out.append(marker)
                    if trace is not None:
                        trace.append((token, marker, "Old Solis operator: " + tag))
                elif token.startswith("~") and token in self.marker_to_grammar:
                    out.append(token)
                elif self._is_word(token):
                    match = self._match_phrase(tokens, i)
                    if match:
                        end, key, kind = match
                        converted = old_case(self.fwd[key], kind)
                        out.append(converted)
                        if trace is not None:
                            trace.append(("".join(tokens[i:end]), converted, "Old Solis inherited fusion"))
                        i = end
                        continue
                    converted, how = self._encode_word(token, tokens, i)
                    out.append(converted)
                    if trace is not None:
                        trace.append((token, converted, how))
                else:
                    out.append(token)
                i += 1
            return "".join(out)

        i = 0
        while i < len(tokens):
            token = tokens[i]
            if token in self.marker_to_grammar:
                tag = "[[%s]]" % self.marker_to_grammar[token]
                out.append(tag)
                if trace is not None:
                    trace.append((token, tag, "Old Solis operator"))
            elif self._is_word(token):
                low = token.lower()
                if low in (OLD_QUESTION_PARTICLE, OLD_CALL_PARTICLE):
                    if trace is not None:
                        trace.append((token, "(dropped)", "Old Solis sentence particle"))
                    if i + 1 < len(tokens) and tokens[i + 1].isspace():
                        rest = tokens[i + 1][1:]
                        if rest:
                            out.append(rest)
                        i += 1
                elif low in (OLD_AND_INITIAL, OLD_AND_FINAL, OLD_AND_MEDIAL):
                    out.append(old_case("and", old_case_kind(token)))
                else:
                    converted, how = self._decode_word(token)
                    out.append(converted)
                    if trace is not None:
                        trace.append((token, converted, how))
            else:
                out.append(token)
            i += 1
        return "".join(out)

    def to_old(self, text):
        return self._translate(text, "en2old")

    def to_solis(self, text):
        return self.to_old(text)

    def to_english(self, text):
        return self._translate(text, "old2en")

    def explain(self, text, direction="en2old"):
        trace = []
        result = self._translate(text, direction, trace)
        return result, trace

    def pronounce(self, word):
        low = word.lower()
        spans = syllables(low)
        if len(spans) <= 1:
            return low
        # Old Solis initial stress is retained through inflection.
        first = next((a for a, b in spans if any(c in VOWELS for c in low[a:b])), 0)
        return "-".join(seg.upper() if a <= first < b else seg for a, b in spans
                        for seg in [low[a:b]])

    def say(self, text):
        self.validate(text)
        out = []
        for token in self._tokens(text):
            out.append(self.pronounce(token) if self._is_word(token) else token)
        return "".join(out)


# --------------------------------------------------------------------------
# Self test
# --------------------------------------------------------------------------
def selftest():
    import random
    import string
    s = Solis()
    old = OldSolis()
    samples = [
        "The old guard walked through the dark valley before the storm.",
        "And so we remember, and we survive.",
        "Because we fight, we live! Do you hear me?",
        "I have 3 ships, 1,000 soldiers and 2.5 miles of fire.",
        "NASA launched iPhone-class McDonald's drones; they don't care.",
        "Salt and pepper, and then... and",
        "He said: \"Never again.\" (She agreed.)",
        "Line one\nand line two\nand",
        "Antidisestablishmentarianism is a very long word.",
        "x", "A", "I", "AND", "And", "aNd", "",
        "He asked, \"Are you well?\" and I said no.",
        "Did he say \"no\"? Yes!",
        "In the beginning, the walkers unwalked the unwalked roads of the planets.",
        "I'm sure we've seen it; she's gone, they'd left, you won't stay.",
        "OF THE PEOPLE, Of The People, of the people, Of the people.",
        "Thank you. Hello! Goodbye?",
        "He went, they gone, women and children, the men's feet.",
        "Happily, the unhappiness of the unbreakable starships was endless.",
        "twenty-one soldiers; thirteen, twelve, six, seven, zero.",
        "?!  ...?\n!?",
        "The dog's bone, John's gun, it's its, that's what's here.",
        "I [[evid:direct]] saw [[case:acc]] the ship [[focus]].",
        "[[modal:necessary]] We [[pron:we.inclusive]] we inclusive must leave.",
        "[[aspect:iterative]] They [[pron:abstract]] they abstract return?",
    ]
    bad = 0
    for t in samples:
        so = s.to_solis(t)
        back = s.to_english(so)
        if back != t:
            bad += 1
            print("FAIL:", repr(t), "->", repr(so), "->", repr(back))
    old_samples = [
        "The old guard walked through the dark valley before the storm.",
        "Because we survived, we remember! Do you hear me?",
        "I [[evid:direct]] saw [[case:acc]] the ship [[focus]].",
        "NASA launched iPhone-class drones; they do not care.",
        "He said: \"Never again.\" (She agreed.)",
        "we inclusive and they abstract are here.",
    ]
    for t in old_samples:
        encoded = old.to_old(t)
        if old.to_english(encoded) != t:
            bad += 1
            print("FAIL (Old Solis):", repr(t), repr(encoded), repr(old.to_english(encoded)))
            break

    # Every explicit feature operator must survive in both historical registers.
    for engine, encode in ((s, s.to_solis), (old, old.to_old)):
        for tag in engine.grammar_to_marker:
            source = "A [[%s]] signal." % tag
            if engine.to_english(encode(source)) != source:
                bad += 1
                print("FAIL (operator):", tag)
                break
    # Every surviving Old Solis lexical/fused form must reverse uniquely.
    for source in old.fwd:
        if old.to_english(old.to_old(source)) != source:
            bad += 1
            print("FAIL (Old lexicon):", source)
            break

    rnd = random.Random(1234)

    # raw character fuzz
    alphabet = string.ascii_letters + string.digits + " .,?!;:'-\n\""
    for _ in range(20000):
        t = "".join(rnd.choice(alphabet) for _ in range(rnd.randint(0, 40)))
        if s.to_english(s.to_solis(t)) != t:
            bad += 1
            print("FAIL (random):", repr(t))
            break

    # Old Solis random text round-trip (separate phonology and morphology).
    for _ in range(2500):
        t = "".join(rnd.choice(alphabet + "()") for _ in range(rnd.randint(0, 45)))
        if old.to_english(old.to_old(t)) != t:
            bad += 1
            print("FAIL (Old random):", repr(t), repr(old.to_old(t)))
            break

    # single random words
    for _ in range(20000):
        w = "".join(rnd.choice(string.ascii_lowercase) for _ in range(rnd.randint(1, 10)))
        so = s.to_solis(w)
        if s.to_english(so) != w:
            bad += 1
            print("FAIL (word):", w, so)
            break

    # vocabulary fuzz: lexicon words, inflections, prefixes, groups, punctuation
    pool = list(s.fwd) + sorted(s.stems) + list(IRREGULAR)
    keys = [k for k, _, _, _ in SUFFIXES]
    for _ in range(4000):
        stem = rnd.choice(sorted(s.stems))
        pool.append(join_en(stem, rnd.choice(keys)))
        pool.append(rnd.choice(["un", "re", "dis", "mis", "over"]) + stem)
        pool.append(join_en(join_en(stem, rnd.choice(keys)), rnd.choice(keys)))
    seps = [" ", " ", " ", "  ", ", ", ". ", "? ", "! ", "\n", "'", " \"", "\" ", "... ", "- "]
    for _ in range(30000):
        parts = []
        for _ in range(rnd.randint(1, 8)):
            w = rnd.choice(pool)
            c = rnd.random()
            if c < 0.2:
                w = w.capitalize()
            elif c < 0.27:
                w = w.upper()
            parts.append(w)
            parts.append(rnd.choice(seps))
        t = "".join(parts)
        if s.to_english(s.to_solis(t)) != t:
            bad += 1
            print("FAIL (vocab):", repr(t), repr(s.to_solis(t)))
            break

    # decoding arbitrary Solis must never crash
    for _ in range(20000):
        t = "".join(rnd.choice(string.ascii_letters + " '.?") for _ in range(rnd.randint(0, 30)))
        s.to_english(t)
        s.say(t)

    try:
        s.to_solis("caf\u00e9")
        bad += 1
        print("FAIL: invalid character not rejected")
    except InvalidCharacterError:
        pass
    print("selftest:", "PASSED" if bad == 0 else "%d FAILURES" % bad)
    return bad == 0


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------
def _rules(which="modern"):
    if which == "old":
        print(OLD_SOLIS_RULES)
    else:
        print(__doc__.split("THE RULES OF MODERN SOLIS (MSS)")[1])


def _grammar_rules():
    print(__doc__.split("24. GRAMMATICAL OPERATORS.")[1])


def _print_lexicon(s, filt=None):
    rows = s.lexicon_rows(filt)
    if not rows:
        print("(no matches)")
        return
    print("%-14s %-22s %s" % ("English", "Solis", "build"))
    for en, so, note in rows:
        print("%-14s %-22s %s" % (en, so, note))
    if not filt:
        print("\nOLD SOLIS ROOTS")
        for r in sorted(ROOTS):
            print("  %-6s %s" % (r, ROOTS[r]))


def _repl(s):
    old = OldSolis()
    mode = "en2sol"
    print("Solis translator. :en :sol :old :olden :say <text> :lex [filter] :rules [old] :quit")
    while True:
        try:
            labels = {"en2sol": "EN->MODERN", "sol2en": "MODERN->EN",
                      "en2old": "EN->OLD", "old2en": "OLD->EN"}
            line = input("[%s] > " % labels[mode])
        except (EOFError, KeyboardInterrupt):
            print()
            return
        cmd = line.strip()
        if cmd in (":quit", ":q"):
            return
        if cmd == ":en" or cmd == ":modern":
            mode = "en2sol"
        elif cmd == ":sol":
            mode = "sol2en"
        elif cmd == ":old":
            mode = "en2old"
        elif cmd == ":olden":
            mode = "old2en"
        elif cmd == ":rules" or cmd == ":rules modern":
            _rules("modern")
        elif cmd == ":rules old":
            _rules("old")
        elif cmd.startswith(":lex"):
            _print_lexicon(s, cmd[4:].strip() or None)
        elif cmd.startswith(":say"):
            try:
                text = cmd[4:].strip()
                engine = old if mode in ("en2old", "old2en") else s
                print(engine.say(text))
            except ValueError as e:
                print("Error:", e)
        else:
            try:
                if mode == "en2sol":
                    result = s.to_solis(line)
                elif mode == "sol2en":
                    result = s.to_english(line)
                elif mode == "en2old":
                    result = old.to_old(line)
                else:
                    result = old.to_english(line)
                print(result)
            except ValueError as e:
                print("Error:", e)


def main(argv=None):
    p = argparse.ArgumentParser(description="Modern Solis <-> English translator")
    p.add_argument("command", nargs="?",
                   choices=["en2sol", "sol2en", "en2old", "old2en", "explain", "say", "lexicon",
                            "rules", "grammar", "selftest"])
    p.add_argument("text", nargs="*", help="text to translate")
    p.add_argument("-f", "--file", help="read input from file")
    p.add_argument("-o", "--out", help="write output to file")
    p.add_argument("--stats", action="store_true", help="show word-length stats of the Solis text")
    p.add_argument("--reverse", action="store_true", help="with explain: treat input as Solis")
    p.add_argument("--en", action="store_true", help="with say: input is English; translate first")
    p.add_argument("--era", choices=["modern", "old"], default="modern",
                   help="era for explain/say/rules commands")
    a = p.parse_intermixed_args(argv)
    s = Solis()
    old = OldSolis()

    if a.command is None:
        return _repl(s)
    if a.command == "rules":
        return _rules(a.era)
    if a.command == "grammar":
        return _grammar_rules()
    if a.command == "selftest":
        sys.exit(0 if selftest() else 1)
    if a.command == "lexicon":
        return _print_lexicon(s, " ".join(a.text) or None)

    if a.file:
        with open(a.file, encoding="utf-8") as fh:
            text = fh.read()
    elif a.text:
        text = " ".join(a.text)
    else:
        text = sys.stdin.read()

    try:
        if a.command == "explain":
            engine = old if a.era == "old" else s
            direction = "sol2en" if a.reverse else "en2sol"
            result, trace = engine.explain(text, direction)
            for src, dst, how in trace:
                print("%-16s -> %-22s [%s]" % (src, dst, how))
            print("\n" + result)
            return
        if a.command == "say":
            engine = old if a.era == "old" else s
            solis_text = engine.to_solis(text) if a.en else text
            if a.en:
                print(solis_text)
            print(engine.say(solis_text))
            return
        if a.command == "en2sol":
            result = s.to_solis(text)
        elif a.command == "sol2en":
            result = s.to_english(text)
        elif a.command == "en2old":
            result = old.to_old(text)
        else:
            result = old.to_english(text)
    except ValueError as e:
        sys.exit("Error: %s" % e)

    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(result)
    else:
        print(result)
    if a.stats:
        solis_side = result if a.command == "en2sol" else text
        st = s.stats(solis_side)
        print("[%d words, avg %.1f letters, longest %d]" % (st["words"], st["avg"], st["max"]),
              file=sys.stderr)


if __name__ == "__main__":
    main()
