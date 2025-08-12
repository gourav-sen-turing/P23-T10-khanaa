"""This module stores functions that check syllable's ambiguity."""

from khanaa.thai_script import CONSONANTS, DIACRITICS, VOWELS

def find_donee_end(vowel: str, silent_before: str, coda: str,
        silent_after: str, silent_before_style: str,
        silent_after_style: str) -> bool:
    """Check if onset of following word can be interpreted as this word's coda.

    This returns True if the word doesn't have coda (open syllable),
    making it possible for a following word's onset to be misinterpreted
    as this word's coda.

    Returns False if:
    - Word has a coda
    - Word has silent_before/after that are visible (not 'hide' style)
    - Vowel already has inherent coda (like ย, ว in ไอ, เอา)
    """
    # If word has coda, it can't accept another coda
    if coda:
        return False

    # If vowel has inherent coda (sound_coda), it can't accept another coda
    if VOWELS[vowel]['sound_coda']:
        return False

    # If there's visible silent_before, it blocks ambiguity
    if silent_before and silent_before_style != 'hide':
        return False

    # If there's visible silent_after, it blocks ambiguity
    if silent_after and silent_after_style != 'hide':
        return False

    # Otherwise, this word can potentially accept a coda (is "donee")
    return True

def find_donor_end(vowel: str, silent_before: str, coda: str,
        silent_after: str, silent_before_style: str,
        silent_after_style: str, tone_mark: str,
        vowel_form: str) -> bool:
    """Check if this word's coda can be interpreted as following word's onset.

    This returns True if the word has a coda (or pseudo-coda) that could
    be misinterpreted as the onset of a following word.

    Returns True if:
    - Word has actual coda
    - Word has 'plain' style silent_before (looks like coda)
    - Word has 'plain' style silent_after (looks like coda)
    - Vowel has inherent j/w that could be donor
    """
    # If word has actual coda, it can donate
    if coda:
        return find_donor_end_coda(vowel, vowel_form, tone_mark)

    # Check if silent_before in plain style can act as coda
    if silent_before and silent_before_style == 'plain':
        return True

    # Check if silent_after in plain style can act as coda
    if silent_after and silent_after_style == 'plain':
        return True

    # Check if vowel has j/w component that can be donor
    return find_donor_end_jw(vowel, silent_before, silent_before_style, tone_mark)

def find_donor_end_coda(vowel: str, vowel_form: str, tone_mark: str) -> bool:
    """Check if actual coda can be donor.

    Usually returns True, but there might be special cases where
    the vowel form or tone mark position makes it unambiguous.
    """
    # For now, if there's a coda, it can usually be a donor
    return True

def find_donor_end_jw(vowel: str, silent_before: str,
        silent_before_style: str, tone_mark: str) -> bool:
    """Check if vowel's inherent j/w can be donor.

    Some vowels like ไอ, เอา have inherent codas that might be
    misinterpreted as onsets of the next word.
    """
    # Check if vowel has sound_coda (j or w)
    if not VOWELS[vowel]['sound_coda']:
        return False

    # If there's visible silent_before, it might block the ambiguity
    if silent_before and silent_before_style != 'hide':
        return False

    # Vowels with j/w coda can be donors
    return True

def find_donor_start(onset: str, form: str) -> bool:
    """Check if this word's onset can be interpreted as preceding word's coda.

    This returns True if the word has more than one onset consonant,
    where the first consonant could be misinterpreted as the coda
    of a preceding word.
    """
    # If onset has only one consonant, it can't donate its beginning
    if len(onset) <= 1:
        return False

    # Check if the form shows clear vowel placement that would prevent ambiguity
    # Look for patterns where vowel is placed after first consonant
    first_consonant = onset[0]

    # Check common vowel patterns that would make it unambiguous
    # These patterns indicate the vowel is clearly after the first consonant
    unambiguous_patterns = [
        f'{first_consonant}ิ',  # -ิ
        f'{first_consonant}ี',  # -ี
        f'{first_consonant}ึ',  # -ึ
        f'{first_consonant}ื',  # -ื
        f'{first_consonant}ุ',  # -ุ
        f'{first_consonant}ู',  # -ู
        f'{first_consonant}ั',  # -ั
        f'{first_consonant}า',  # -า
        f'{first_consonant}ำ',  # -ำ
        f'{first_consonant}ๅ',  # -ๅ
        f'{first_consonant}ะ',  # -ะ
        f'{first_consonant}็',  # -็
        f'{first_consonant}์',  # -์ (kaaran)
    ]

    # Also check for leading vowels placed after first consonant
    # e.g., กเวน (clear vowel placement)
    if len(onset) >= 2:
        pattern_with_second = f'{first_consonant}เ{onset[1]}'
        if pattern_with_second in form:
            return False
        pattern_with_second = f'{first_consonant}แ{onset[1]}'
        if pattern_with_second in form:
            return False
        pattern_with_second = f'{first_consonant}โ{onset[1]}'
        if pattern_with_second in form:
            return False
        pattern_with_second = f'{first_consonant}ไ{onset[1]}'
        if pattern_with_second in form:
            return False
        pattern_with_second = f'{first_consonant}ใ{onset[1]}'
        if pattern_with_second in form:
            return False

    for pattern in unambiguous_patterns:
        if pattern in form:
            return False

    # Special case: if the form starts with a vowel (เ, แ, โ, ไ, ใ),
    # and ALL consonants come after it, then it's NOT a donor
    # because the first consonant is clearly part of this word
    leading_vowels = ['เ', 'แ', 'โ', 'ไ', 'ใ']
    if form and form[0] in leading_vowels:
        # Check if all onset consonants appear together after the vowel
        # e.g., เคว - all consonants (คว) are after เ
        for vowel_char in leading_vowels:
            if form.startswith(vowel_char) and onset in form:
                # Find where onset appears in the form
                idx = form.find(onset)
                if idx > 0:  # onset appears after the leading vowel
                    return False

    # If no unambiguous pattern found, the onset can be a donor
    return True
