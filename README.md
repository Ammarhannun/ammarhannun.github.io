# Ammar Hannun — Portfolio

[Live portfolio](https://ammarhannun.github.io/) · [Latest résumé](https://ammarhannun.github.io/assets/Ammar_Hannun_Resume.pdf)

Portfolio for my AI and software engineering work. It includes 14 project pages, six featured demo videos, work experience and education.

## Maintain the site

Content lives in `build.py`. Edit that source, then regenerate the HTML:

```bash
python3 build.py
python3 scripts/check_site.py
node --check site.js
```

Commit `build.py` and the regenerated `index.html` and `projects/*.html` together. GitHub Pages serves those static files from the default branch. The checks workflow verifies that generated pages match the source and that local files, fragment links and featured demos exist.

## Files

- `build.py`: content and page templates.
- `index.html`, `projects/`: generated pages.
- `styles.css`, `site.js`: shared styles and interactions.
- `assets/videos/`: featured demo clips and posters.
- `assets/projects/`: screenshots and illustrations.
- `assets/Ammar_Hannun_Resume.pdf`: current downloadable résumé.

HTML, CSS and vanilla JavaScript; Python is needed only to regenerate the pages. Media and stylesheet URLs use content hashes to refresh cached assets when they change.

## Contact

- [GitHub](https://github.com/Ammarhannun)
- [LinkedIn](https://www.linkedin.com/in/ammarhannun/)
- Email: aahannun@gmail.com
