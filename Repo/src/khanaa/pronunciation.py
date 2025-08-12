"""This module contains class used to derive word pronunciation."""

from typing import Any

from khanaa.thai_script import (CLUSTERS, CONSONANTS, FALSE_CLUSTERS, VOWELS,
    TONE_IPA)
from khanaa.thai_spelling import find_vowel_length
from khanaa.utils import find_tone

class ThaiToIPA:
    """Convert Thai spelling data to IPA."""
    def __init__(
            self,
            onset: str,
            vowel: str,
            silent_before: str = '',
            coda: str = '',
            silent_after: str = '',
            tone: int = -1,
            **pref: Any) -> None:
        """Input should be already cleaned from Word and tone should
        be realized tone instead of the input tone.
        """
        self.onset = onset
        self.vowel = vowel
        self.silent_before = silent_before
        self.coda = coda
        self.silent_after = silent_after
        self.tone = tone
        
        self.pref = pref

    def convert(self) -> str:
        """Convert Thai syllable to IPA pronunciation."""
        ipa_parts = []

        # Check if we should split the onset into syllables
        # This happens with leading consonants or when split options are enabled
        should_split_syllable = False

        if len(self.onset) > 1:
            # Check for leading consonant pattern
            if CONSONANTS[self.onset[-1]]['class'] == 'low_single':
                # This is a potential leading consonant case
                should_split_syllable = True
            # Check for explicit split options
            elif self.onset[-2:] in CLUSTERS and self.pref['split_true_cluster']:
                should_split_syllable = True
            elif self.onset[-2:] in FALSE_CLUSTERS and self.pref['split_false_cluster']:
                should_split_syllable = True

        # Process onset consonants
        if should_split_syllable and len(self.onset) > 1:
            # Split syllable case: pronounce first consonant(s) separately
            # e.g., สล -> s aʔ . l
            if len(self.onset) == 2:
                first_part = self.onset[0]
                rest_onset = self.onset[1]
            else:
                # For 3+ consonants, split before the last consonant
                first_part = self.onset[:-1]
                rest_onset = self.onset[-1]

            # Add first consonant(s) sound
            if isinstance(first_part, str):
                ipa_parts.append(CONSONANTS[first_part]['sound_onset'])
            else:
                for c in first_part:
                    ipa_parts.append(CONSONANTS[c]['sound_onset'])

            # Add implicit vowel 'aʔ' and tone for first syllable
            ipa_parts.append('aʔ')
            # First syllable with leading consonant typically has tone 1 (low tone)
            ipa_parts.append(TONE_IPA[1])

            # Add syllable break
            ipa_parts.append('.')

            # Process rest of onset
            if isinstance(rest_onset, str):
                ipa_parts.append(CONSONANTS[rest_onset]['sound_onset'])
            else:
                for c in rest_onset:
                    ipa_parts.append(CONSONANTS[c]['sound_onset'])
        else:
            # Regular onset processing
            if self.is_true_cluster and len(self.onset) >= 2:
                # True cluster: pronounce all consonants
                for c in self.onset:
                    ipa_parts.append(CONSONANTS[c]['sound_onset'])
            elif self.is_false_cluster and len(self.onset) >= 2:
                # False cluster: only pronounce the last consonant
                ipa_parts.append(CONSONANTS[self.onset[-1]]['sound_onset'])
            else:
                # Single consonant or non-cluster
                for c in self.onset:
                    ipa_parts.append(CONSONANTS[c]['sound_onset'])

        # Add vowel sound
        vowel_sound = VOWELS[self.vowel]['sound_vowel']
        # Add length marker for long vowels
        if VOWELS[self.vowel]['length'] == 'long':
            vowel_sound += 'ː'
        ipa_parts.append(vowel_sound)

        # Add coda sound if present
        if self.coda:
            ipa_parts.append(CONSONANTS[self.coda]['sound_coda'])

        # Add inherent coda from vowel if present (like ย in ไอ)
        vowel_coda = VOWELS[self.vowel]['sound_coda']
        if vowel_coda:
            ipa_parts.append(vowel_coda)

        # Add tone
        ipa_parts.append(TONE_IPA[self.tone])

        # Join with spaces
        return ' '.join(ipa_parts)

    @property
    def is_true_cluster(self) -> bool:
        true_cluster = False
        if (self.pref['split_true_cluster'] == False
                and len(self.onset) > 1
                and self.onset[-2:] in CLUSTERS):
            true_cluster = True
        return true_cluster

    @property
    def is_leading_con(self) -> bool:
        """Check if this is a leading consonant case (อักษรนำ).

        Leading consonant is when we have 2+ consonants where the
        latter is a single low consonant, and split_leading_con is False.
        """
        return (not self.pref['split_leading_con']
                and len(self.onset) > 1
                and CONSONANTS[self.onset[-1]]['class'] == 'low_single')

    @property
    def is_false_cluster(self) -> bool:
        false_cluster = False
        if (self.pref['split_false_cluster'] == False
                and len(self.onset) > 1
                and self.onset[-2:] in FALSE_CLUSTERS):
            false_cluster = True
        return false_cluster

    @property
    def onset_ipa(self) -> str:
        onset_ipa_chars = []
        convert_onset = self.onset
        if self.is_false_cluster:
            # because false clusters have ซ sound
            convert_onset = convert_onset[:-2] + 'ซ'
        reversed_onset = convert_onset[::-1]
        for index, char in enumerate(reversed_onset):
            if not (index == 0
                    or (index == 1 and self.is_true_cluster)):
                # insert them backward because we're in reverse mode
                onset_ipa_chars.extend(['.',
                    self.find_tone_onset(char), 'aʔ'])
            onset_ipa_chars.append(CONSONANTS[char]['sound_onset'])
        return ' '.join(reversed(onset_ipa_chars))
    
    @staticmethod
    def find_tone_onset(onset_char) -> str:
        """Find IPA tone for syllabic onset character."""
        tone_num = find_tone(onset_char, 'อะ', '', '', False)
        return TONE_IPA[tone_num]

    @property
    def vowel_ipa(self) -> str:
        return VOWELS[self.vowel]['sound_vowel']
    
    @property
    def vowel_coda_ipa(self) -> str:
        return VOWELS[self.vowel]['sound_coda']
    
    @property
    def length_ipa(self) -> str:
        """Return IPA symbol according to vowel length."""
        length_char = ''
        if (find_vowel_length(self.vowel) == 'long'
                or self.pref['vowel_length'] == 'long'):
            length_char = 'ː'
        elif ((not self.coda and not self.vowel_coda_ipa)
                or self.pref['vowel_length'] == 'short'):
            length_char = 'ʔ'
        return length_char
    
    @property
    def coda_ipa(self) -> str:
        coda_char = ''
        if self.coda:
            coda_char = CONSONANTS[self.coda]['sound_coda']
        return coda_char
    
    @property
    def tone_ipa(self) -> str:
        tone_char = ''
        if self.tone in range(5):
            tone_char = TONE_IPA[self.tone]
        return tone_char
