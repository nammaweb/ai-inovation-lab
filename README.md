# Namma Web — Sovereign AI Website (static, zero-dependency)

Plain HTML/CSS/JS. **No `npm install` and no build step are needed**, so it deploys identically on Vercel, GitHub Pages or any static host.

## Deploy on Vercel
1. Push this folder to a GitHub repository (repo root = this folder).
2. Vercel → *Add New → Project* → import the repo. Framework Preset **Other**; Build Command and Output Directory left empty. Deploy.
3. *Settings → Domains* → add `www.nammaweb.com` (and `nammaweb.com` redirecting to www); add the DNS records Vercel shows. SSL is automatic.
4. Updates: commit and push; Vercel redeploys.

## GitHub Pages
Settings → Pages → Deploy from branch → `main` / root. All links are relative. (Security headers and the `/aptitude-test` redirect in `vercel.json` apply only on Vercel; on GitHub Pages `/aptitude-test/` uses a meta-refresh fallback.)

## Contact routing
- `info@nammaweb.com` — collaborations (government, CSR/DMF, enterprise, research, schools/colleges).
- `hr.recruitment.nammaweb@outlook.in` — careers and internship applications.
- `mallikarjunsnandyal@nammaweb.com` — "Connect With Founder".
- Aptitude / college placement test: https://nammawebhiring.vercel.app/ (header button, College CoE, Careers, Fellowships, Contact, footer, and `/aptitude-test/`).
- Phone: +91 92415 27429.

## Editing
Content: `tools/content.py` and `tools/build.py`. Then `python3 tools/build.py` and `python3 tools/verify.py` (Python 3.12, no packages). Images: `tools/optimize_images.py` (needs Pillow and the original photos).

## Google Forms
The 8 application URLs are exact copies of those supplied (`config/forms.json`). Google Forms stores responses in the Google account that owns each form; this website has no database of its own.
