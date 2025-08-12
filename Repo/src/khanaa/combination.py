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
        # Prepare word data dictionary
        word_data = {
            'onset': self._onset,
            'onset_main': self._onset_main,
            'onset_index': self._onset_index,
            'vowel': self._vowel,
            'vowel_form': self._vowel_form,
            'silent_before': self._silent_before,
            'coda': self._coda,
            'silent_after': self._silent_after,
            'tone': self._tone,
            'tone_mark': self._tone_mark,
            'use_pair_onset': self._use_pair_onset,
            'use_leading_h': self._use_leading_h,
            'is_vowel_vague': self._is_vowel_vague,
            'is_low_single_vague': self._is_low_single_vague,
            'is_h_vague': self._is_h_vague
        }
        return combine(word_data, self.pref)

    @property
    def all_tone(self) -> List[str]:
        # Save current tone state
        original_tone = self._tone
        original_tone_realized = self._tone_realized
        original_tone_mark = self._tone_mark
        original_use_pair_onset = self._use_pair_onset
        original_use_leading_h = self._use_leading_h
        original_is_possible_tone = self._is_possible_tone
        original_is_vowel_vague = self._is_vowel_vague

        all_tones = []

        # Generate forms for each tone (0-4)
        for tone in range(5):
            # Set new tone
            self._tone = tone

            # Recalculate tone-related attributes
            self._tone_detail = self._find_tone_detail(self._tone,
                self._tone_phrase, self.pref['low_single_h_thoo'])
            self._is_possible_tone = self._find_is_possible_tone(self._tone,
                self._tone_phrase)
            self._tone_realized = self._find_tone_realized(self._tone,
                self._onset_main, self._vowel, self._coda, self._is_possible_tone)
            self._use_pair_onset = self._find_use_pair_onset(self._tone,
                self._tone_detail, self._onset_class)
            self._use_leading_h = self._find_use_leading_h(self._tone,
                self._tone_detail, self._onset_class)
            self._tone_mark = self._find_tone_mark(self._tone,
                self._tone_detail)

            # Recalculate vowel vague since it depends on tone_mark
            self._is_vowel_vague = self._find_is_vowel_vague(self._onset,
                self.pref['clear_vowel'], self.pref['clear_vowel_onset'],
                self.pref['clear_vowel_tone_mark'], self._tone_mark)

            # Generate form for this tone
            if self._is_possible_tone:
                all_tones.append(self.form)
            else:
                all_tones.append('')

        # Restore original tone state
        self._tone = original_tone
        self._tone_realized = original_tone_realized
        self._tone_mark = original_tone_mark
        self._use_pair_onset = original_use_pair_onset
        self._use_leading_h = original_use_leading_h
        self._is_possible_tone = original_is_possible_tone
        self._is_vowel_vague = original_is_vowel_vague

        return all_tones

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
