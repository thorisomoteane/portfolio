# Thoriso Moteane — portfolio

My portfolio site: featured work, live client sites, skills and every project, measured from my GitHub repos and Vercel account.

Live at **https://thoriso-moteane.vercel.app**

## How it's built

- Plain HTML, CSS and a little JavaScript: no framework, no build step on Vercel.
- `index.html` is generated from the JSON files in `data/` by `scripts/build.py`.
- Design: shadcn/ui component recipes, the Geist typeface, and spacing and type scales from *Refactoring UI*.

## Updating the numbers

1. Replace the files in `data/` with fresh exports.
2. Run `python3 scripts/build.py`.
3. Commit and push; Vercel deploys automatically.
