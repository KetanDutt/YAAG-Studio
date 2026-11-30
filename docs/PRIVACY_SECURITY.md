# Privacy and security

## Data flow

- The app has no server, analytics, remote fonts, CDN requests, or background network traffic. It runs entirely from a single HTML file.
- The one optional network interaction is user-initiated: **Google Calendar** import. Nothing is sent unless the user supplies their own OAuth client ID and completes Google's consent flow. The redirect happens on Google's own domain and returns a short-lived access token in the URL fragment; the app reads it, performs read-only `calendar.events` list requests for the selected year, and never persists the token. Users who never open that dialog make no outbound requests at all.
- Be precise about its bounds: it requests whatever Calendar scope the user's OAuth client is configured for, it reads events only (it never writes, modifies, or deletes), and the fetched titles are copied into the local event box, where they become ordinary settings data subject to the same 100 KB export and 50-date limits described below.
- Calendar year, appearance, and event annotations stay in the browser's `localStorage` until the user exports a JSON setup file.
- Printing/PDF output is handled by the browser/operating system print dialog.
- The uploaded visual reference in `docs/reference/` is a local project file, not transmitted by the app.

## Input handling

- Imported setup JSON is limited to 100 KB and treated as untrusted configuration, not executable content.
- Option values are normalized against allowlists; title, subtitle, footer, and event text have length bounds.
- Calendar text is rendered as text nodes (`textContent`); imported strings are not inserted as markup.
- Custom colors must be valid six-digit hex values before assignment to design variables.
- Google Calendar tokens are held in memory only, are never written to `localStorage`, and the stored client ID is the user's own public identifier, not a secret. No refresh token is requested or kept.
- The auth redirect handler posts back to the opener with a same-origin target and closes the popup; no data is sent anywhere else.
- Event entries are limited to 3,000 characters and 50 valid date entries; invalid dates are skipped with feedback.

## User guidance

JSON setup exports may contain personal event labels, including names, birthdays, and appointments. Treat an exported setup as personal data: store and share it accordingly. Pixel output (PNG export) contains whatever labels are visible on the sheet. Browser local storage is device/profile-specific; clear browser site/file data if settings should be removed. Some browsers restrict localStorage on `file://` pages; export settings before switching browsers or use a local static server.
