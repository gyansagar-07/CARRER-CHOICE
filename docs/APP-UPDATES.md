# CareerChoice web-app updates

## User experience

- The dashboard displays an **Update available** notice when the remote `app-version.json` is newer than the version embedded in the current page.
- Selecting the dashboard notice opens **Settings → About & updates**.
- About displays the installed page version, latest published version, release notes, a **Check for updates** action and an **Update now** action.
- The service worker downloads the new app shell in the background and waits until the user chooses **Update now**. It then activates the new worker and reloads the page.
- Existing CareerChoice browser data is kept in the existing `careerchoice.v3.local` localStorage key; update code does not clear or migrate it.

## Publishing a future release

For every website release:

1. Increment the version in the `app-version` meta tag in `careerchoice.html`.
2. Update `app-version.json` with the same version, release date and concise release notes.
3. Change the `CACHE_NAME` in `sw.js` to include that version (for example `careerchoice-shell-v1.0.2`). This ensures a new service-worker install is detected.
4. Commit and push to `main`. The Pages workflow publishes the new files.
5. Verify the deployed dashboard and Settings → About & updates on a browser that has the previous service worker installed.

## Important limitations

- Updates require an internet connection to check and download a release.
- A browser may delay service-worker checks according to its own update policy; users can also manually select **Check for updates**.
- Local browser data is preserved, but data stored in a different browser/device is not synchronised by this static preview.
- This is a static GitHub Pages prototype. It does not yet have accounts or cloud sync.
