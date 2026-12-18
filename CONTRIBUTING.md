# Contributing an article

Thanks for helping improve the QuickLink Blog. All contributions go through a public pull request and a maintainer makes the merge decision.

## Steps

1. Fork this repository on GitHub so you can propose a contribution.
2. Add an original Markdown article below posts/.
3. Add its metadata to the root index.json.
4. Check the Validate blog contribution workflow on your pull request and fix any reported format or path errors.
5. Wait for a maintainer to review and merge it. The workflow never merges automatically.

See templates/index-entry.json and templates/post.md for examples. The entry's path must start with /posts/ and point to the Markdown file in the same pull request. A nested slug is allowed; each slug segment should use lowercase letters, digits, and hyphens.

The timestamp fields are local India time (Asia/Kolkata, UTC+05:30). Do not calculate or add a separate UTC value. The website converts it automatically.

## Public-content and contribution permission

A public pull request exposes its proposed files before merge. Do not submit a post that should remain private. By submitting your article, you confirm that you created it or have the necessary rights and grant QLYNK Production a perpetual, worldwide, royalty-free, non-exclusive permission to host, reproduce, format, display, and distribute the accepted article as part of QuickLink and its backups, previews, and promotional links. You keep your ownership. This permission does not authorize anyone else to republish or adapt your article elsewhere.

Credits are generated from the pull request author's public GitHub profile after merge. Do not edit credits.json. The verified mark is assigned by the site only to the specified internal GitHub accounts.
