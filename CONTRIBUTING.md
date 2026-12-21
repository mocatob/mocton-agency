# Contributing

Thanks for your interest in the Mocton Agency website. This repository
holds a single static site — no build step, no dependencies.

## Ground rules

- The site code is MIT licensed (see [LICENSE](LICENSE)). The Mocton
  name, logo, and brand assets are **not** MIT licensed; see
  [docs/BRAND-USAGE.md](docs/BRAND-USAGE.md). Contributions must not
  reuse the brand for other projects.
- Keep claims honest. No invented testimonials, sales numbers, client
  logos, or income promises. Mockups, demos, and example scores must be
  labelled as what they are.
- Keep the site dependency-free: plain HTML, CSS, and JavaScript in
  `index.html` and `demos/`. No trackers, no external fonts or scripts.
- Respect `prefers-reduced-motion` for any new animation.
- English only on the public site and in these docs.

## Making a change

1. Open an issue first for anything larger than a typo, so we can agree
   on direction before you spend time on it.
2. Edit the file, then test locally:

   ```bash
   python3 -m http.server 8000
   # visit http://localhost:8000
   ```

3. Check the page at mobile width (around 390px) and desktop width,
   with keyboard navigation, and with reduced motion enabled.
4. Update [CHANGELOG.md](CHANGELOG.md) under a new dated heading.
5. Open a pull request describing what changed and how you tested it.

## Reporting problems

- Site bugs and content errors: open a GitHub issue, or email
  mocatobaco@gmail.com.
- Security issues: follow [SECURITY.md](SECURITY.md) — do not open a
  public issue for a vulnerability.
- Product support: see [SUPPORT.md](SUPPORT.md).
