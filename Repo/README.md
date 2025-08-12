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

# Turn 1: Model A response

## Analysis of Requirements

Based on the test file and existing code structure, I need to implement:

### 1. **Core Components**
- **`combine()` function in `speller.py`**: Main function to combine word components into spelled form
- **`form` property in `Combination` class**: Generate the spelled Thai word
- **`all_tone` property in `Combination` class**: Generate all 5 tone variations
- **IPA conversion in `ThaiToIPA.convert()` method**: Convert Thai to International Phonetic Alphabet

### 2. **Ambiguity Detection Functions** in `ambiguity.py`:
- **`find_donee_end()`**: Check if word can receive onset from following word as its coda
- **`find_donor_end()`**: Check if word's coda can be interpreted as following word's onset
- **`find_donor_start()`**: Check if word's onset can be interpreted as preceding word's coda

### 3. **Key Features to Implement**:
- Thai syllable spelling with complex rules for:
- Onset clusters (true and false clusters)
- Vowel forms (with/without coda)
- Silent consonants (before and after coda)
- Tone marks and tone realization
- Various diacritic styles (kaaran, phinthu, yaamakkaan)
- Settings for:
- Clear vowel placement
- Cluster splitting options
- Low single consonant handling
- ห นำ (leading h) usage
- Vowel length and form variations

### 4. **Test Requirements Analysis**:
From the tests, I can see that:
- `test_general`: Basic word spelling with various components
- `test_onset_tone`: Tone variations for different onset classes
- `test_onset_cluster`: Tone handling for cluster onsets
- `test_setting_*`: Various setting combinations affecting spelling
- `test_to_ipa`: IPA pronunciation generation
- `test_donee/donor_*`: Ambiguity detection functions

## Implementation Approach

1. **Start with `combine()` function** - This is the core spelling logic
2. **Implement `form` and `all_tone` properties** - These depend on combine()
3. **Implement ambiguity detection functions** - These analyze word boundaries
4. **Implement IPA conversion** - This requires phonetic analysis
5. **Test and refine** - Ensure all test cases pass

The implementation will need to carefully handle:
- Thai script peculiarities (vowels before/after/around consonants)
- Tone mark placement rules
- Various spelling preferences and settings
- Edge cases for clusters, silent letters, and special vowels
