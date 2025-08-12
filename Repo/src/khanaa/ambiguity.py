"""This module stores functions that check syllable's ambiguity."""

from khanaa.thai_script import CONSONANTS, DIACRITICS, VOWELS

def find_donee_end(vowel: str, silent_before: str, coda: str,
        silent_after: str, silent_before_style: str,
        silent_after_style: str) -> bool:
    """Check if onset of the following word can be interpreted as this word's coda.

    This will return True if:
    - The word has no coda
    - The word has no silent_before/silent_after (or they are hidden)
    - The vowel doesn't already have a coda sound

    Ex. ตา will return True because if followed by กลม, it can be ตา+กลม or ตาก+ลม
    """
    # If there's already a coda, return False
    if coda:
        return False

    # If the vowel already has a coda sound (like ไอ, เอา), return False
    if VOWELS[vowel]['sound_coda']:
        return False

    # If there's visible silent_before, return False
    if silent_before and silent_before_style not in ['hide']:
        return False

    # If there's visible silent_after, return False
    if silent_after and silent_after_style not in ['hide']:
        return False

    return True

def find_donor_end(vowel: str, silent_before: str, coda: str,
        silent_after: str, silent_before_style: str,
        silent_after_style: str, tone_mark: str,
        vowel_form: str) -> bool:
    """Check if this word's coda can be interpreted as onset of following word.

    This will return True if:
    - The word has a coda that can be an onset
    - OR the word has plain-style silent_before that can be an onset
    - OR the word has plain-style silent_after that can be an onset
    - OR the vowel has a consonant at the end that can be an onset

    Ex. ตาก will return True because ก can be onset of following word
    """
    # Check if coda can be donor
    if coda and not find_donor_end_coda(vowel, vowel_form, tone_mark):
        return True

    # Check if silent_before in plain style can be donor
    if silent_before and silent_before_style == 'plain':
        return True

    # Check if silent_after in plain style can be donor
    if silent_after and silent_after_style == 'plain':
        return True

    # Check if vowel has j/w that can be donor
    if find_donor_end_jw(vowel, silent_before, silent_before_style, tone_mark):
        return True

    return False

def find_donor_end_coda(vowel: str, vowel_form: str, tone_mark: str) -> bool:
    return False

def find_donor_end_jw(vowel: str, silent_before: str,
        silent_before_style: str, tone_mark: str):
    return False

def find_donor_start(onset: str, form: str) -> bool:
    """Check if this word's onset can be interpreted as coda of preceding word.

    This will return True if:
    - The word has more than one onset consonant
    - The first consonant could be a coda

    Ex. กลม will return True because ก can be coda of preceding word
    """
    # If onset has only one consonant, it can't donate
    if len(onset) <= 1:
        return False

    # Check if first consonant could be a coda
    # All consonants can be coda except for some special cases
    first_consonant = onset[0]

    # Check if it's a consonant that can't be coda
    if first_consonant in CONSONANTS:
        coda_class = CONSONANTS[first_consonant]['coda_class']
        # If it has no coda class (empty string), it can't be coda
        if coda_class == '':
            return False

    # Additional check: if the word starts with a clear vowel pattern,
    # the onset before it might not be donatable
    # For example, if form starts with a vowel character (เ, แ, โ, ไ, ใ)
    if form and form[0] in 'เแโไใ':
        # Check if this is a "clear vowel" case where onset is split
        # If the vowel appears before all onsets, first onset can't be donated
        if onset[0] != form[0]:  # Vowel is not part of onset
            return False

    return True
