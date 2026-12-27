# Mocton Agency

![Mocton Agency cover](assets/cover-mocton.png)

**Mocton Agency** is an independent digital studio building ready to run
AI workflows and digital products, not raw prompts.

Live site: **https://moctonagency.com/**

This repository contains the official website: a dependency free static
site with a 24 item build and product catalog (with filters and search),
an autoplaying showcase slider, live in browser demos, Services and
About sections, and links to the official stores.

## Catalog

One package per problem, validated and test run before listing:

- **Security**, Mocton Bug Hunter, Duplicate Is Not Dead ebook, Mocton Learning Roadmap (free),
  Report That Gets Paid, Mocton SignGuard (open build)
- **Agents**, Mocton Agent Shield Audit, Mocton Agent Operator Kit,
  Mocton Agent Autopilot OS
- **Video & Design**, Mocton Video Creator, Mocton UI UX Design,
  Mocton Explainer Video, Mocton Shorts Autopilot Factory
- **Growth**, Mocton PageChange Radar, GEO Visibility Kit,
  Mocton Opportunity Radar, Mocton SEO Content Factory,
  Mocton Lead Qualification Factory, Mocton WhatsApp Lead to Booking
- **Automation & Code**, n8n Lead Machine,
  Mocton Code Review Test Gate, Mocton DevOps Deploy Gate

Showcase slides are animated mockups of the workflow logic, and example
scores are labelled as examples. Workflow packages are $5, Bug Hunter is $25, the ebook is $9,
and the learning roadmap is free.

## Live demos

Working mini tools running locally in the browser, no signup, nothing
uploaded:

- **PageChange Radar**, `demos/pagechange-radar.html`
- **Agent Shield scanner**, `demos/agent-shield.html`
- **WhatsApp Booking**, `demos/whatsapp-booking.html`

## Official stores

- Gumroad: https://mocton.gumroad.com/
- Whop: https://whop.com/mocton/
- Agensi: https://www.agensi.io/skills/mocton-bug-hunter

## Brand

The Mocton mark is a futuristic **M inside an open O ring** with a lime
dot, on a dark background. Vector masters:

- `assets/logo-mocton.svg`, primary logo with wordmark
- `assets/icon-mocton.svg`, mark only (favicon, avatar)
- `assets/logo-mocton-mono.svg`, single color mark, transparent
- `assets/logo-mocton.png` (1024×1024), `assets/icon-mocton.png`
  (512×512), `assets/cover-mocton.png` (1600×900), raster exports

Colors: Ink `#070B12`, Panel `#0B1220`, Bone `#F4F1EA`,
Muted `#9FB0C7`, Lime `#C6F135`, Cobalt `#2654FF`.

See the [Brand Guide](docs/BRAND-GUIDE.md) and
[Brand Usage](docs/BRAND-USAGE.md) rules.

## Repository layout

```text
index.html            Home page: hero, showcase, catalog, demos,
                      services, about, stores, FAQ
404.html              Branded not-found page
demos/                Live in browser demo tools
assets/               Logo masters (SVG + PNG) and cover
docs/                 Terms, Privacy, Refund, Brand Usage/Guide, License
sitemap.xml           Search engine sitemap
robots.txt            Crawler rules
manifest.webmanifest  Web app manifest
SECURITY.md           Vulnerability reporting policy
SUPPORT.md            How to get help
CONTRIBUTING.md       Contribution rules
CHANGELOG.md          Dated change history
```

## Run locally

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

No build step, no dependencies, no trackers.

## Docs and policies

- [Terms of Use](docs/TERMS.md) · [Privacy Policy](docs/PRIVACY.md) ·
  [Refund Policy](docs/REFUND.md)
- [Brand Usage](docs/BRAND-USAGE.md) · [Brand Guide](docs/BRAND-GUIDE.md)
- [Security](SECURITY.md) · [Support](SUPPORT.md) ·
  [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

## Contact

- Email: hello@moctonagency.com
- Website: https://moctonagency.com/
- X: https://x.com/moctonagency

© 2026 Mocton Agency.

## License

The code in this repository is licensed under the [MIT License](LICENSE).

The Mocton name, logo, and brand assets (including the files in `assets/`)
are not covered by the MIT License and remain the property of Mocton.
Please do not use them to imply endorsement or affiliation.
