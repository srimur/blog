# The Quiet Machine — Personal Blog

A clean, fast, zero-dependency static blog. No frameworks. No build steps. No databases. Just HTML, Markdown, and thought.

## 🚀 Setup (5 minutes)

### Step 1: Create a GitHub Repository

1. Go to [github.com/new](https://github.com/new)
2. Name it **`yourusername.github.io`** (for root domain) OR any name like `blog`
3. Make it **Public**
4. Don't initialize with README (we already have files)

### Step 2: Push This Code

```bash
cd blog-site
git init
git add -A
git commit -m "initial blog setup"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

### Step 3: Enable GitHub Pages

1. Go to your repo → **Settings** → **Pages**
2. Under "Source", select **Deploy from a branch**
3. Branch: **main**, folder: **/ (root)**
4. Click **Save**
5. Wait ~2 minutes. Your blog will be live at:
   - `https://yourusername.github.io/` (if repo is named `yourusername.github.io`)
   - `https://yourusername.github.io/blog/` (if repo is named `blog`)

## ✍️ Writing Posts

### Option A: Using the Admin Tool (recommended)

```bash
# Create a new post (type content in terminal)
python admin.py new

# Create a new post (opens your text editor)
python admin.py edit

# List all posts
python admin.py list

# Delete a post
python admin.py delete

# Push changes live
python admin.py publish
```

### Option B: Manually

1. Write a `.md` file in the `posts/` folder
2. Add an entry to `posts/index.json`:
   ```json
   {
       "slug": "my-post-slug",
       "title": "My Post Title",
       "date": "2026-04-08",
       "tag": "coding",
       "excerpt": "A short description for the listing page.",
       "readTime": "5 min read"
   }
   ```
3. Commit and push

## 📁 File Structure

```
blog-site/
├── index.html          ← The entire blog viewer (single file!)
├── admin.py            ← Local admin tool for writing posts
├── posts/
│   ├── index.json      ← Post metadata (auto-managed by admin.py)
│   ├── my-first-post.md
│   └── another-post.md
└── README.md
```

## 🏷️ Available Tags

- `coding` — Programming, software, tech
- `psychology` — Mind, behavior, cognition
- `modernity` — Culture, society, digital life
- `science` — Research, discoveries, scientific thinking
- `thoughts` — General essays, reflections, philosophy

## 🎨 Customization

### Change the Blog Name
Edit `index.html` — search for "The Quiet Machine" and replace with your blog name.

### Change Colors
Edit the CSS variables at the top of `index.html`:
```css
:root {
    --bg: #0e0f0f;           /* background */
    --accent: #c8a86e;        /* gold accent */
    --code: #6bbd99;          /* coding tag color */
    --psych: #b07cc3;         /* psychology tag color */
    /* ... etc */
}
```

### Add a Custom Domain
1. Buy a domain (Namecheap, Cloudflare, etc.)
2. In your repo, create a file called `CNAME` with just your domain: `yourdomain.com`
3. Set DNS: point your domain to GitHub's IPs (see [GitHub docs](https://docs.github.com/en/pages/configuring-a-custom-domain-for-github-pages))

## 📝 Markdown Guide

Your posts support:
- `## Headings` and `### Subheadings`
- `**bold**` and `*italic*`
- `` `inline code` `` and code blocks with ` ``` `
- `> blockquotes`
- `- unordered lists`
- `[links](url)` and `![images](url)`

## License

Your words, your blog, your rules.
