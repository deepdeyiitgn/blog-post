# Plan for Links When Connectivity Is Unreliable

A link depends on two things: a network connection and a destination that is available. If readers may be in a low-signal area, travelling, or working through an outage, plan how they can still find the most important information. A useful fallback does not need to copy an entire website; it needs to help someone continue safely.

> **Key idea:** Offline readiness means testing what actually remains available without a connection.

## Put essential context beside the link

Include the details a person may need before opening the page. For an event, that could be the date, start time, location, and a contact route. For a guide, a short summary can help someone decide whether to save it for later. Keep the information concise and avoid putting sensitive details in a public message.

If the page can be downloaded or printed, tell readers how to prepare while they still have a connection. For a team process, keep an approved copy in the storage service the team already uses and identify which version is current. A file with no date or version label can create confusion when several copies circulate.

## Understand what “offline” means

A page that opened once may not work fully without a connection. The browser could have cached only the basic HTML, while images, media, or interactive features still require the network. A service worker may save selected resources, but it cannot guarantee that every route or future update is available offline.

Set expectations clearly. Say whether a saved copy includes images, whether a form can be submitted later, and how someone should handle changes made after the copy was saved. Do not promise that data will sync until you know how the application handles conflicts and retrying.

## Test the fallback on a real device

Use this short offline test before relying on a saved copy:

1. **Turn off connectivity** on the device.
2. **Open the saved page or file** and follow its important links.
3. **Check what still works**, including text, images, and forms.
4. **Restore the connection** and confirm the live destination is current.

Test more than the happy path. Try a slow connection, close and reopen the browser, and check whether the saved version still appears. If a refresh fails, explain how to retry and whether any unsent form data will remain. A retry button should not erase a person’s work or sign them out unexpectedly.

## Keep information fresh and private

Display a last-updated time on material that can become stale, such as schedules or instructions. If offline copies may be outdated, show that fact instead of presenting them as current. Remove cached information that should no longer remain on a shared device, especially when it contains personal or account details.

An offline plan is a small part of a reliable service. A short fallback, clear freshness information, and a device-level test help people understand what they can still do until the connection returns.