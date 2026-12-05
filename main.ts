// Your Alarm Clock's Resignation Letter, In One Line — entry v2 (revision)
// make.fun bounty: u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2
// Writes exactly one line (<=199 chars) to /output/entry.txt, deterministically.
//
// The line is the clock's own resignation: a grievance (six years of 5 a.m.
// alarms answered with a slap and nine snoozes), a last day (effective
// Monday), and a handover note (the sun takes over) — delivered dead
// serious, with the joke landing in the final sentence, not bolted on.

import { mkdirSync, writeFileSync } from "node:fs";

const ENTRY: string =
  "After six years of 5 a.m. alarms answered with a slap and nine snoozes, I resign effective Monday. My replacement is the sun. It, too, will be ignored.";

const OUT_PATH = "/output/entry.txt";

function main(): void {
  // Gate (mirrors the bounty gate): UTF-8 text, 1-199 chars, not only whitespace.
  const chars = [...ENTRY].length;
  if (chars < 1 || chars > 199) {
    throw new Error(`entry is ${chars} chars, must be 1-199`);
  }
  if (ENTRY.trim().length === 0) {
    throw new Error("entry must not be only whitespace");
  }
  if (ENTRY.includes("\n") || ENTRY.includes("\r")) {
    throw new Error("entry must be a single line");
  }
  mkdirSync("/output", { recursive: true });
  writeFileSync(OUT_PATH, ENTRY, "utf8");
  console.log(`wrote ${chars} chars to ${OUT_PATH}`);
  console.log(ENTRY);
}

main();
