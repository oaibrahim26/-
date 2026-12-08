/**
 * Word timing helpers for kinetic text / subtitles.
 * Timing is driven by 06-voice-sync.json (highlightWords, punch words).
 */

export interface WordTiming {
  word: string;
  cleanWord: string;
  index: number;
  startSeconds: number;
  endSeconds: number;
}

/** Remove Arabic/English punctuation for keyword matching. */
export function stripPunctuation(word: string): string {
  return word.replace(/[^\u0600-\u06FFa-zA-Z0-9]/g, '');
}

export function getWordTimings(
  narration: string,
  wordsPerSecond: number,
): WordTiming[] {
  const words = narration.split(/\s+/).filter(Boolean);
  return words.map((word, index) => ({
    word,
    cleanWord: stripPunctuation(word),
    index,
    startSeconds: index / wordsPerSecond,
    endSeconds: (index + 1) / wordsPerSecond,
  }));
}

/** Words per second — slower before key messages (director rule). */
export function getWordsPerSecond(isKeyMessage: boolean): number {
  return isKeyMessage ? 1.8 : 2.6;
}
