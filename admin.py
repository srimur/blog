#!/usr/bin/env python3
"""
Blog Admin Tool — The Quiet Machine
====================================
Run this script from your blog repo directory to create, list, or delete posts.
It manages the posts/ folder and posts/index.json automatically.

Usage:
    python admin.py new       — Create a new post interactively
    python admin.py list      — List all posts
    python admin.py delete    — Delete a post
    python admin.py publish   — Git add, commit, push to deploy

Requirements:
    - Python 3.7+
    - Git installed and repo initialized
"""

import json
import os
import re
import sys
from datetime import datetime

POSTS_DIR = "posts"
INDEX_FILE = os.path.join(POSTS_DIR, "index.json")

VALID_TAGS = ["coding", "psychology", "modernity", "science", "thoughts"]


def ensure_posts_dir():
    os.makedirs(POSTS_DIR, exist_ok=True)
    if not os.path.exists(INDEX_FILE):
        with open(INDEX_FILE, "w") as f:
            json.dump([], f)


def load_index():
    with open(INDEX_FILE, "r") as f:
        return json.load(f)


def save_index(posts):
    with open(INDEX_FILE, "w") as f:
        json.dump(posts, f, indent=4)


def slugify(title):
    slug = title.lower().strip()
    slug = re.sub(r'[^a-z0-9\s-]', '', slug)
    slug = re.sub(r'[\s-]+', '-', slug)
    return slug.strip('-')


def calc_read_time(text):
    words = len(text.split())
    mins = max(1, round(words / 220))
    return f"{mins} min read"


def new_post():
    print("\n╔══════════════════════════════════════╗")
    print("║       NEW POST — The Quiet Machine    ║")
    print("╚══════════════════════════════════════╝\n")

    # Title
    title = input("  Title: ").strip()
    if not title:
        print("  ✗ Title cannot be empty.")
        return

    # Tag
    print(f"\n  Tags: {', '.join(VALID_TAGS)}")
    tag = input("  Tag: ").strip().lower()
    if tag not in VALID_TAGS:
        print(f"  ✗ Invalid tag. Choose from: {', '.join(VALID_TAGS)}")
        return

    # Excerpt
    excerpt = input("\n  Excerpt (1-2 sentences for the listing): ").strip()
    if not excerpt:
        print("  ✗ Excerpt cannot be empty.")
        return

    # Date
    date_str = input(f"\n  Date [{datetime.now().strftime('%Y-%m-%d')}]: ").strip()
    if not date_str:
        date_str = datetime.now().strftime('%Y-%m-%d')

    # Slug
    slug = slugify(title)
    print(f"\n  Slug: {slug}")

    # Content
    print("\n  Now write your post content.")
    print("  You can use Markdown (## headings, **bold**, `code`, > quotes, - lists)")
    print("  Type your content, then press Ctrl+D (Mac/Linux) or Ctrl+Z (Windows) when done.\n")
    print("  --- START WRITING BELOW THIS LINE ---\n")

    lines = []
    try:
        while True:
            line = input()
            lines.append(line)
    except EOFError:
        pass

    content = "\n".join(lines).strip()

    if not content:
        print("\n  ✗ Post content cannot be empty.")
        return

    # Alternative: open in editor
    md_path = os.path.join(POSTS_DIR, f"{slug}.md")

    # Save markdown file
    with open(md_path, "w") as f:
        f.write(content)

    # Update index
    index = load_index()
    # Remove existing post with same slug if any
    index = [p for p in index if p["slug"] != slug]
    index.append({
        "slug": slug,
        "title": title,
        "date": date_str,
        "tag": tag,
        "excerpt": excerpt,
        "readTime": calc_read_time(content)
    })
    save_index(index)

    print(f"\n  ✓ Post created: {md_path}")
    print(f"  ✓ Index updated: {INDEX_FILE}")
    print(f"\n  Run 'python admin.py publish' to push it live.\n")


def new_post_editor():
    """Alternative: create post metadata, then open .md file in your editor."""
    print("\n╔══════════════════════════════════════╗")
    print("║       NEW POST (editor mode)          ║")
    print("╚══════════════════════════════════════╝\n")

    title = input("  Title: ").strip()
    if not title:
        print("  ✗ Title cannot be empty.")
        return

    print(f"\n  Tags: {', '.join(VALID_TAGS)}")
    tag = input("  Tag: ").strip().lower()
    if tag not in VALID_TAGS:
        print(f"  ✗ Invalid tag. Choose from: {', '.join(VALID_TAGS)}")
        return

    excerpt = input("\n  Excerpt: ").strip()
    date_str = input(f"  Date [{datetime.now().strftime('%Y-%m-%d')}]: ").strip()
    if not date_str:
        date_str = datetime.now().strftime('%Y-%m-%d')

    slug = slugify(title)
    md_path = os.path.join(POSTS_DIR, f"{slug}.md")

    # Create a starter file
    with open(md_path, "w") as f:
        f.write(f"Write your post here using Markdown.\n\n## First Section\n\nStart writing...\n")

    # Update index
    index = load_index()
    index = [p for p in index if p["slug"] != slug]
    index.append({
        "slug": slug,
        "title": title,
        "date": date_str,
        "tag": tag,
        "excerpt": excerpt,
        "readTime": "1 min read"
    })
    save_index(index)

    # Try to open in editor
    editor = os.environ.get("EDITOR", "")
    if editor:
        print(f"\n  Opening {md_path} in {editor}...")
        os.system(f'{editor} "{md_path}"')

        # Recalculate read time after editing
        with open(md_path, "r") as f:
            content = f.read()
        for p in index:
            if p["slug"] == slug:
                p["readTime"] = calc_read_time(content)
        save_index(index)
    else:
        print(f"\n  ✓ Created: {md_path}")
        print(f"  Edit this file with your favorite editor, then run 'python admin.py publish'.")
        print(f"  Tip: set your EDITOR env var (e.g., export EDITOR=code) to auto-open files.\n")


def list_posts():
    index = load_index()
    if not index:
        print("\n  No posts yet. Run 'python admin.py new' to create one.\n")
        return

    index.sort(key=lambda p: p["date"], reverse=True)

    print(f"\n  {'DATE':<14} {'TAG':<14} {'TITLE'}")
    print(f"  {'─'*12}   {'─'*12}   {'─'*40}")
    for p in index:
        print(f"  {p['date']:<14} {p['tag']:<14} {p['title']}")
    print(f"\n  Total: {len(index)} posts\n")


def delete_post():
    index = load_index()
    if not index:
        print("\n  No posts to delete.\n")
        return

    list_posts()
    slug = input("  Enter slug to delete: ").strip()
    post = next((p for p in index if p["slug"] == slug), None)

    if not post:
        print(f"  ✗ No post found with slug '{slug}'")
        return

    confirm = input(f"  Delete '{post['title']}'? (y/N): ").strip().lower()
    if confirm != 'y':
        print("  Cancelled.")
        return

    # Remove from index
    index = [p for p in index if p["slug"] != slug]
    save_index(index)

    # Remove markdown file
    md_path = os.path.join(POSTS_DIR, f"{slug}.md")
    if os.path.exists(md_path):
        os.remove(md_path)

    print(f"  ✓ Deleted '{post['title']}'\n")


def publish():
    print("\n  Publishing to GitHub Pages...\n")
    os.system('git add -A')

    msg = input("  Commit message [update blog]: ").strip()
    if not msg:
        msg = "update blog"

    os.system(f'git commit -m "{msg}"')
    os.system('git push origin main')

    print("\n  ✓ Pushed! Your site will update in ~1 minute.")
    print("  Visit: https://<your-username>.github.io/<repo-name>/\n")


def update_readtime():
    """Recalculate read times for all posts."""
    index = load_index()
    for p in index:
        md_path = os.path.join(POSTS_DIR, f"{p['slug']}.md")
        if os.path.exists(md_path):
            with open(md_path, "r") as f:
                p["readTime"] = calc_read_time(f.read())
    save_index(index)
    print("  ✓ Read times updated.\n")


def print_help():
    print("""
╔══════════════════════════════════════════╗
║   Blog Admin — The Quiet Machine         ║
╚══════════════════════════════════════════╝

  Commands:
    new        Create a new post (write in terminal)
    edit       Create a new post (open in $EDITOR)
    list       List all posts
    delete     Delete a post
    publish    Git commit & push to deploy
    fix-times  Recalculate read times
    help       Show this message

  Examples:
    python admin.py new
    python admin.py list
    python admin.py publish
""")


def main():
    ensure_posts_dir()

    if len(sys.argv) < 2:
        print_help()
        return

    cmd = sys.argv[1].lower()

    commands = {
        "new": new_post,
        "edit": new_post_editor,
        "list": list_posts,
        "delete": delete_post,
        "publish": publish,
        "fix-times": update_readtime,
        "help": print_help,
    }

    fn = commands.get(cmd)
    if fn:
        fn()
    else:
        print(f"  ✗ Unknown command: {cmd}")
        print_help()


if __name__ == "__main__":
    main()
