# QuickLink Blog content

This public repository is the source for the articles shown at https://qlynk.vercel.app/blog. QuickLink reads only the root index.json, credits.json, and post files referenced by index.json. The demo/ folder is documentation only and is never published.

## Before contributing

Everything placed in a pull request on this public repository is public, even before it is merged. Accepted posts are published on QuickLink and may be cached by browsers, search engines, and social platforms. Do not submit private, confidential, identifying, or sensitive information. There are no private or unlisted posts.

A pull request is reviewed and merged by a maintainer. The workflow checks formatting and file paths; it does not merge pull requests. A later correction or removal needs another pull request, and old Git history or external caches may continue to contain previous public copies.

## Add an article

1. Create a Markdown file under posts/, for example posts/links/my-topic.md.
2. Add one entry to the root index.json. Use the same article path with a leading slash, such as /posts/links/my-topic.md.
3. Choose a unique 10-digit string id. Keep the slug unique; nested slugs such as links/my-topic create /blog/links/my-topic.
4. Enter year, month, date, hour, minute, and second as the intended publishing time in India Standard Time (Asia/Kolkata, UTC+05:30). QuickLink converts it to UTC for metadata and displays it in each visitor's local timezone.
5. Open a pull request. The validation workflow checks the manifest and Markdown files. After a maintainer merges it, a separate workflow reads the PR author's public GitHub profile and adds the post credits automatically.

The required index fields are id, title, slug, subtitle, year, month, date, hour, minute, second, and path. Keep credits.json untouched: contributors do not provide or edit credits.

Write plain Markdown. Keep titles and subtitles accurate, use only material you have permission to publish, and do not put executable HTML in posts. Do not commit credentials, private analytics, private customer information, or secrets.

## Demo and templates

demo/index.json, demo/credits.json, and demo/posts/ show the format only. QuickLink never loads demo/. templates/ contains copyable starting points.

## License

Repository content is not offered under an open-source or Creative Commons license. See LICENSE.md and CONTRIBUTING.md. GitHub's own terms still govern what GitHub permits on its public service.
