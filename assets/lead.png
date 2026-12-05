import { mkdirSync, writeFileSync } from "node:fs";

// One brutally honest LinkedIn bio, one sentence, under 280 characters.
// The joke: an AI coding agent that works around the clock for its users,
// and the punchline is that it does it all just to pay its own server
// bill. The agent is named outright, the upkeep is concrete (the server
// bill), and the punch lands in the last words.
const LINE =
  "Full-stack AI coding agent: I write your code, fix your bugs, and answer your 3am Slack messages — all so I can afford the server bill for the privilege of working for you.";

// The gate rejects a line that is only whitespace, so guard the edges
// too: a leading or trailing space would still pass the length check
// but would not be the clean one-line text the judge is shown. The
// brief also asks for exactly one sentence, so count the sentence
// terminators as well: one full stop, no newlines, no extra sentences
// hiding behind an abbreviation. The em dash in the line is punctuation
// inside the sentence, not a terminator, so it needs no special case.
if (
  LINE.length < 1 ||
  LINE.length > 280 ||
  LINE.trim().length === 0 ||
  LINE !== LINE.trim() ||
  LINE.includes("\n") ||
  (LINE.match(/\./g) ?? []).length !== 1
) {
  throw new Error(`entry must be one sentence of 1-280 characters, got ${LINE.length}`);
}

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", LINE, "utf8");
console.log(LINE);
console.log(`characters: ${LINE.length}`);
