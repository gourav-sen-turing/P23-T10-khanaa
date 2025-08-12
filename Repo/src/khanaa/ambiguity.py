"""This module stores functions that check syllable's ambiguity."""

from khanaa.thai_script import CONSONANTS, DIACRITICS, VOWELS

def find_donee_end(vowel: str, silent_before: str, coda: str,
        silent_after: str, silent_before_style: str,
        silent_after_style: str) -> bool:
    raise NotImplementedError("find_donee_end not implemented")

def find_donor_end(vowel: str, silent_before: str, coda: str,
        silent_after: str, silent_before_style: str,
        silent_after_style: str, tone_mark: str,
        vowel_form: str) -> bool:
    raise NotImplementedError("find_donor_end not implemented")

def find_donor_end_coda(vowel: str, vowel_form: str, tone_mark: str) -> bool:
    return False

def find_donor_end_jw(vowel: str, silent_before: str,
        silent_before_style: str, tone_mark: str):
    return False

def find_donor_start(onset: str, form: str) -> bool:
    raise NotImplementedError("find_donor_start not implemented")
