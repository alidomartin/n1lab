#!/usr/bin/env node

import dictionary from 'dictionary-en';
import nspell from 'nspell';

function countLetter(word, letter) {
  const lowerWord = word.toLowerCase();
  const lowerLetter = letter.toLowerCase();
  return [...lowerWord].filter(c => c === lowerLetter).length;
}

async function main() {
  const args = process.argv.slice(2);
  if (args.length < 2) {
    console.error('Usage: node scripts/letter_count.js <word> <letter>');
    process.exit(1);
  }

  const [word, letter] = args;

  if (letter.length !== 1) {
    console.error('Error: <letter> must be a single character.');
    process.exit(1);
  }

  const speller = nspell(dictionary);
  const isCorrect = speller.correct(word);

  if (!isCorrect) {
    const suggestions = speller.suggest(word);
    console.warn(`Warning: "${word}" may be misspelled.`);
    if (suggestions.length > 0) {
      console.warn(`Did you mean: ${suggestions.slice(0, 3).join(', ')}?`);
    }
  }

  const count = countLetter(word, letter);
  console.log(`"${word}" contains ${count} "${letter.toLowerCase()}".`);
}

main().catch(err => {
  console.error(err.message);
  process.exit(1);
});
