# Use UTM Names That Stay Readable

UTM parameters label where a visit came from and which campaign brought it in. They are useful when a team wants to compare channels or understand which message brought people to a page. Their value depends on consistency. If one post uses “Spring Launch” and another uses “spring_launch,” a report may treat them as two separate campaigns even though the team meant the same thing.

> **Key idea:** UTM data is useful only when everyone uses the same names for the same things.

## Give each field one job

A common setup has three fields and one optional label:

- **Source:** the platform or partner, such as a newsletter or social network.
- **Medium:** the channel type, such as email, social, or print.
- **Campaign:** the initiative, such as a product announcement or seasonal guide.
- **Content (optional):** a label for comparing two versions of a message.

Before creating several links, write down what each field means for your project. If “source” sometimes means the platform and sometimes means the person who sent a message, the results will be hard to compare. A short shared guide helps teammates choose the same values.

## Choose a small naming convention

Lowercase words, a consistent separator, and a predictable date style reduce accidental duplicates. Keep names descriptive enough to recognize later, but avoid internal shorthand that only one person understands. For example, a team might use source “newsletter,” medium “email,” and campaign “summer-reading-guide.”

`utm_source=newsletter&utm_medium=email&utm_campaign=summer-reading-guide`

The values should answer a reporting question, not reproduce the entire message.

Use a content label only when you need to distinguish creative versions or placements. If every link receives a different label without a clear comparison in mind, reports become noisy. Decide in advance whether “header,” “footer,” “image-a,” or “image-b” will help someone make a real decision.

## Protect privacy in URLs

Do not place names, email addresses, customer numbers, account IDs, or confidential project labels in tracking parameters. A URL can appear in browser history, analytics dashboards, screenshots, chat messages, and referrer data. Use a broad campaign label rather than a value that identifies an individual.

Also remember that tracking labels describe a visit source; they do not prove who clicked or why. Keep your measurement limited to what the project needs, explain tracking where appropriate, and follow the privacy rules that apply to your audience.

## Test before distributing

Open the complete URL and check that it reaches the correct page. Confirm that each value is spelled as your naming guide specifies and that the destination still works without the parameters. Test a link from each channel you plan to use, since some platforms may rewrite or preview URLs.

When a report looks wrong, inspect the raw parameter values before changing the campaign. A difference in capitalization, separator, or spelling may be the cause. Keep a small campaign register with the destination, owner, start date, and naming values. That record makes it easier to reuse a successful convention and avoid creating duplicates.

A readable UTM system does not need to be complicated. A few well-defined fields, a shared naming rule, and a pre-publication check can make later comparisons much more useful.