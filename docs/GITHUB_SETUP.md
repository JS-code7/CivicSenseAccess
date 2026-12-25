# Private GitHub Setup

Suggested repository name: `civicsense-access-mobile` (Visibility: **PRIVATE**).

```bash
cd CivicSenseAccess
git init
git add .
git commit -m "Initial CivicSense Access v2.0 native mobile & FastAPI backend"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/civicsense-access-mobile.git
git push -u origin main
```

Never commit `.env`, API keys, signing keystores, local `.db` files, or private uploads.
