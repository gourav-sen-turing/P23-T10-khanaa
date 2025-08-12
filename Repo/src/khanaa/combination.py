"""This module contains class that combine word data with methods."""

from typing import List

from khanaa.ambiguity import find_donee_end, find_donor_end, find_donor_start
from khanaa.pronunciation import ThaiToIPA
from khanaa.speller import combine
from khanaa.word import Word

class Combination(Word):
    """Combine finding word data part from Word with methods.
    
    For information for each methods, see Kham.
    """
    
    @property
    def form(self) -> str:
        # Prepare word data dictionary for the combine function
        word_data = {
            'onset': self._onset,
            'vowel_form': self._vowel_form,
            'silent_before': self._silent_before,
            'coda': self._coda,
            'silent_after': self._silent_after,
            'tone_mark': self._tone_mark,
            'use_pair_onset': self._use_pair_onset,
            'use_leading_h': self._use_leading_h,
            'is_vowel_vague': self._is_vowel_vague,
            'is_low_single_vague': self._is_low_single_vague,
            'is_h_vague': self._is_h_vague,
            'onset_index': self._onset_index,
            'onset_main': self._onset_main
        }

        # Use the combine function from speller module
        return combine(word_data, self.pref)

    @property
    def all_tone(self) -> List[str]:
        """Return list of all 5 tone variations (0-4) of the word."""
        result = []

        # Save original tone
        original_tone = self.tone

        # Generate words for each tone (0-4)
        for tone_num in range(5):
            # Create a new instance with the specific tone
            word_with_tone = self.__class__(
                self.onset, self.vowel, self.silent_before,
                self.coda, self.silent_after, tone_num, **self.pref
            )

            # Check if this tone is possible with this word
            if word_with_tone._is_possible_tone:
                result.append(word_with_tone.form)
            else:
                result.append('')

        return result

    @property
    def reading(self) -> str:
        # it's _tone_realized not _tone
        # because we want spelled word sound, not the input one.
        thai_to_ipa = ThaiToIPA(self._onset, self._vowel, self._silent_before,
            self._coda, self._silent_after, self._tone_realized, **self.pref)
        return thai_to_ipa.convert()
    
    @property
    def is_donee_end(self) -> bool:
        return find_donee_end(self._vowel, self._silent_before, self._coda,
            self._silent_after, self.pref['silent_before_style'],
            self.pref['silent_after_style'])
    
    @property
    def is_donor_end(self) -> bool:
        return find_donor_end(self._vowel, self._silent_before, self._coda,
            self._silent_after, self.pref['silent_before_style'],
            self.pref['silent_after_style'], self._tone_mark,
            self._vowel_form)
    
    @property
    def is_donor_start(self) -> bool:
        return find_donor_start(self._onset, self.form)
