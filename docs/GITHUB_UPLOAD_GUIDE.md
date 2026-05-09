# GitHub Upload Guide

```bash
git init
git branch -M main
git add .
git commit -m "Build AstraMLOps production AI lifecycle platform"
git remote add origin https://github.com/faixankh/astramloops.git
git push -u origin main
```

If replacing an existing repository:

```bash
git remote remove origin 2>/dev/null
git remote add origin https://github.com/faixankh/astramloops.git
git push -u origin main --force
```
