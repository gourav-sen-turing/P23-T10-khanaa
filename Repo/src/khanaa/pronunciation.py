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
        """Convert Thai syllable to IPA pronunciation.

        Returns IPA string with spaces between onset, vowel, coda, and tone.
        """
        ipa_parts = []

        # Handle onset
        if self.onset:
            # Check if we should split the onset
            should_split = False

            if len(self.onset) == 2:
                # Check for leading consonant case
                # Leading consonants are pronounced separately when:
                # - It's not a true or false cluster
                # - split_leading_con is False (default behavior)
                if (self.onset not in CLUSTERS
                        and self.onset not in FALSE_CLUSTERS):
                    # This is a leading consonant case
                    # Leading consonants are always pronounced separately in IPA
                    should_split = True
                # Check for true cluster case
                elif (self.pref['split_true_cluster'] == True
                        and self.onset in CLUSTERS):
                    should_split = True
                # Check for false cluster case
                elif (self.pref['split_false_cluster'] == True
                        and self.onset in FALSE_CLUSTERS):
                    should_split = True

            if should_split and len(self.onset) > 1:
                # Split into syllables
                # First part becomes a syllable with 'aʔ' and low tone
                first_onset = self.onset[0]
                if first_onset in CONSONANTS:
                    ipa_parts.append(CONSONANTS[first_onset]['sound_onset'])
                    ipa_parts.append('aʔ')
                    ipa_parts.append(TONE_IPA[1])  # Low tone
                    ipa_parts.append('.')

                # Second part
                second_onset = self.onset[-1]
                if second_onset in CONSONANTS:
                    ipa_parts.append(CONSONANTS[second_onset]['sound_onset'])
            else:
                # Regular onset handling - no splitting
                onset_sounds = []
                for cons in self.onset:
                    if cons in CONSONANTS:
                        onset_sounds.append(CONSONANTS[cons]['sound_onset'])
                if onset_sounds:
                    ipa_parts.append(''.join(onset_sounds))

        # Handle vowel
        if self.vowel and self.vowel in VOWELS:
            vowel_info = VOWELS[self.vowel]
            vowel_sound = vowel_info['sound_vowel']

            # Adjust vowel length
            if vowel_info['length'] == 'long' and ':' not in vowel_sound:
                vowel_sound += 'ː'

            ipa_parts.append(vowel_sound)

            # Add vowel coda sound if exists
            if vowel_info['sound_coda']:
                ipa_parts.append(vowel_info['sound_coda'])

        # Handle coda
        if self.coda and self.coda in CONSONANTS:
            coda_sound = CONSONANTS[self.coda]['sound_coda']
            if coda_sound:
                ipa_parts.append(coda_sound)

        # Handle tone
        if self.tone >= 0 and self.tone <= 4:
            ipa_parts.append(TONE_IPA[self.tone])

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
    def is_false_cluster(self) -> bool:
        false_cluster = False
        if (self.pref['split_false_cluster'] == False
                and len(self.onset) > 1
                and self.onset[-2:] in FALSE_CLUSTERS):
            false_cluster = True
        return false_cluster

    @property
    def is_leading_con(self) -> bool:
        """Check if this is a leading consonant case."""
        leading_con = False
        if (self.pref['split_leading_con'] == False
                and len(self.onset) == 2
                and self.onset not in CLUSTERS
                and self.onset not in FALSE_CLUSTERS
                and CONSONANTS[self.onset[-1]]['class'] != 'low_single'):
            leading_con = True
        return leading_con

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
