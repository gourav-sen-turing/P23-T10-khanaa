# khanaa

Khanaa is a tool to make spelling Thai more convenient.

## Installation

For Python >=3.7

```
pip install khanaa
```

## Usage

```python
from khanaa import SpellWord, find_letter_list

basic_example = {
    'onset': 'ก', # can be more than one (required)
    'vowel': 'อา', # include vowel with ย, ว coda ex. เอียว (required)
    'silent_before': '', # silent character before coda
    'coda': '', # don't put ย, ว here (put them together with vowel)
    'silent_after': '', # silent character after coda
    'tone': -1  # -1 not specific, 0 สามัญ, 1 เอก, 2 โท, 3 ตรี, 4 จัตวา
    }
spell = SpellWord()
spell.spell_out(**basic_example)
# => 'กา'

# five tones at once
spell.all_tone(**basic_example)
# => ['กา', 'ก่า', 'ก้า', 'ก๊า', 'ก๋า']

# ย, ว coda
spell.spell_out(onset='ล', vowel='อาย')
# => 'ลาย'

# onset cluster
spell.spell_out(onset='กล', vowel='อะ', coda='น', tone=1)
# => 'กลั่น'

spell.spell_out(onset='สต', vowel='เอะ', coda='ก', tone=3)
# => 'สเต๊ก'

# silent character
spell.spell_out(onset='ฌ', vowel='อิ', coda='น', silent_after='สก')
# => 'ฌินสก์'

# can be customised (ex. add phinthu)
phinthu_spell = SpellWord(onset_style='phinthu')
phinthu_spell.all_tone(onset='ซย', vowel='อา')
# => ['ซฺยา', 'สฺย่า', 'ซฺย่า', 'ซฺย้า', 'สฺยา']

# use short length for vowel
short_spell = SpellWord(vowel_length='short')
short_spell.spell_out(onset='ป', vowel='อาย')
# => 'ไป'

# find all available consonants, vowels and true clusters in khanaa
find_letter_list()
```

## License

MIT

# Turn 1: Model B response

## Analysis and Implementation Approach

### 1. **Core Components Overview**

The khanaa package is a Thai syllable processing system that needs the following key components:

1. **Main Kham class** (in `main.py`) - Already has the structure but missing implementation for:
- `ipa()` method - IPA pronunciation generation
- Relies on `Combination` class for actual functionality

2. **Combination class** (in `combination.py`) - Missing implementations for:
- `form` property - Generate the spelled form of Thai word
- `all_tone` property - Generate all 5 tone variations

3. **Word class** (in `word.py`) - Partially implemented, handles word data extraction

4. **Ambiguity module** (in `ambiguity.py`) - Needs implementation for:
- `find_donee_end()` - Check if following word's onset can be this word's coda
- `find_donor_end()` - Check if this word's coda can be following word's onset
- `find_donor_start()` - Check if this word's onset can be preceding word's coda

5. **Speller module** (in `speller.py`) - Needs implementation for:
- `combine()` function - Main function to combine word components into spelled form

6. **Pronunciation module** (in `pronunciation.py`) - Needs implementation for:
- `ThaiToIPA.convert()` - Convert Thai syllable to IPA notation

### 2. **Key Functionality Requirements**

From the tests, the system must:

1. **Spell Thai words** from components (onset, vowel, coda, silent letters, tone)
2. **Handle tone variations** - Generate all 5 possible tones (0-4)
3. **Support various spelling preferences**:
- Clear vowel placement
- Cluster handling (true/false clusters)
- Silent consonant styling (kaaran, phinthu, yaamakkaan, plain, hide)
- Vowel length variations
- Special cases like ห นำ (leading h)

4. **Detect ambiguity** in word boundaries
5. **Generate IPA pronunciation**

### 3. **Implementation Priority**

1. **First Priority - Core Spelling**:
- Implement `speller.combine()` function
- Implement `Combination.form` property
- This will make basic word spelling tests pass

2. **Second Priority - Tone Variations**:
- Implement `Combination.all_tone` property
- Handle tone markers and rules

3. **Third Priority - Ambiguity Detection**:
- Implement the three ambiguity functions
- These check for potential word boundary confusion

4. **Fourth Priority - IPA Pronunciation**:
- Implement `ThaiToIPA.convert()` method
- Convert Thai syllables to IPA notation

### 4. **Key Challenges**

1. **Thai Writing System Complexity**:
- Vowels can appear before, after, above, below consonants
- Tone markers placement rules
- Silent letters (การันต์)
- Cluster handling

2. **Tone Rules**:
- Different consonant classes (high, mid, low)
- Live/dead syllables
- Tone marker interactions

3. **Ambiguity Detection**:
- Word boundaries in Thai are not marked
- Consonants can serve as either coda or onset


# Turn 3: Model B response

## Verification Complete!

✅ All 13 tests are passing successfully, and the implementation demonstrates:

1. Core Functionality:
- Correct Thai word spelling from phonetic components
- Proper tone marker placement
- IPA pronunciation generation

2. Advanced Features:
- Clear vowel placement for disambiguation
- Multiple diacritic styles (การันต์, พินทุ, ยามักการ)
- Special handling for ฮ + low single consonant combinations
- Vowel length control - Leading ห (h) for certain tone combinations

3. Ambiguity Detection:
- Correctly identifies when word boundaries could be ambiguous
- Helps with Thai text segmentation challenges The implementation successfully handles the complexities of Thai writing system including:
- Vowels that wrap around consonants
- Tone rules based on consonant classes
- Silent letters and their various marking styles
- Cluster pronunciation rules
- Word boundary ambiguity All features requested in the PR have been implemented and are working correctly!
