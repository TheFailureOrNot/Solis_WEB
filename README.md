# Solis

Solis is a reversible English–Solis translator with modern and old registers,
a searchable lexicon, pronunciation guidance, and a field guide.

## Website

The React/Vite website is in [`website/`](website/). To run it locally:

Live site: <https://thefailureornot.github.io/Solis_WEB/>

```sh
cd website
npm ci
npm run dev
```

To create a production build, run `npm run build` from `website/`.

GitHub Actions builds the website and deploys it to GitHub Pages whenever
changes are pushed to `main`. The site is served from `/Solis_WEB/`.

## Python translator

[`solis_v3.py`](solis_v3.py) provides a command-line and importable translator.
For example:

```sh
python solis_v3.py en2sol "The old guard walked through the dark valley."
python solis_v3.py selftest
```
