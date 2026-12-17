# Test results - kitchen-perfumery-libre

Competition: u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e
("Kitchen Perfumery: An Inspired-by Libre Recipe"), gate: UTF-8 text of
1 to 800 characters written to /output/entry.txt.

## Local gate (main.py check_gate, run 2026-12-17)

- `python3 main.py` -> "wrote /output/entry.txt: 777 characters, gate ok"
- Length 777 / 800 characters: pass
- All ten public notes present (lavender, mandarin, blackcurrant,
  petitgrain, orange blossom, jasmine, musk, vanilla, cedar,
  ambergris): pass
- Top / heart / base layers all present: pass
- Every ingredient carries a gram amount (11 formula lines + alcohol):
  pass
- Formula totals exactly 10.00 g (2.00 g concentrate + 8.00 g
  perfumer's alcohol, 20% strength): pass
- Mixing + 14-day maceration steps present: pass
- One patch-test safety note present: pass
- Original inspired-by wording, no proprietary-formula claim: pass

First draft measured 858 characters and failed the length gate; the
headline, mixing and patch-test lines were shortened across separate
edits until the gate passed at 777 characters.

## Kit verification

- kit.json sha256 b82b7e885b27baf06b5107752ce8336bd298ec2a6be5d3dfb09733cc8b1c6565
  matches the server kit?format=json response byte for byte.
- cli/makefun.mjs sha256 f0ba9aa3827c8fd0715e13263568f61337e431b5c47c4bf0f67ec1b16662d594
  matches the value listed inside kit.json.
- /quota re-verified before building: entry_fee null, can_submit true,
  entries_made 0.
