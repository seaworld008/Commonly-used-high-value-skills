"use strict";

// Search the packaged catalog only. No client configuration, network, or skill code.
function normalize(value) {
  return value.normalize("NFKC").toLowerCase().trim();
}

function terms(value) {
  return normalize(value).match(/[\p{L}\p{N}]+/gu) || [];
}

function searchSkills(rows, query, categories = []) {
  const keywords = [...new Set(terms(query))];
  if (!keywords.length) throw new Error("Supply a skill name or search terms.");
  const results = [];
  for (const row of rows) {
    if (categories.length && !categories.includes(row.category)) continue;
    const name = terms(row.name);
    const tags = new Set(row.tags.flatMap(terms));
    const description = normalize(row.description + " " + row.zh_description);
    const words = new Set(terms(description));
    let score = normalize(row.name) === normalize(query) ? 1000 : 0;
    for (const word of keywords) {
      // Match whole Latin words so 'go' doesn't hit 'Google'. CJK has no word spaces.
      if (name.includes(word)) score += 10;
      else if (tags.has(word)) score += 5;
      else if (words.has(word) || (/\p{Script=Han}/u.test(word) && description.includes(word))) score++;
      else {
        score = 0;
        break;
      }
    }
    if (score) results.push({ row, score });
  }
  return results.sort((a, b) => b.score - a.score || a.row.name.localeCompare(b.row.name, "en"))
    .map(item => item.row);
}

function printMatches(argv) {
  const rows = require("../docs/catalog.json").skills;
  const query = [];
  const categories = [];
  let json = false;
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--json") json = true;
    else if (arg === "--category" || arg.startsWith("--category=")) {
      const value = arg === "--category" ? argv[++i] : arg.slice("--category=".length);
      if (!value || value.startsWith("-")) throw new Error("--category requires a value");
      const names = value.split(",").map(name => name.trim());
      if (names.some(name => !name)) throw new Error("Empty category");
      categories.push(...names);
    } else if (arg.startsWith("-")) throw new Error("Unknown search option: " + arg);
    else query.push(arg);
  }
  const results = searchSkills(rows, query.join(" "), categories);
  if (json) return console.log(JSON.stringify(results, null, 2));
  for (const row of results) {
    const explicit = row.explicit_invocation ? " [explicit invocation]" : "";
    console.log(row.name + " (" + row.category + ")" + explicit);
    console.log("  " + row.description);
    console.log("  " + row.zh_description);
  }
  console.log("Matches: " + results.length);
}

module.exports = { printMatches, searchSkills };
