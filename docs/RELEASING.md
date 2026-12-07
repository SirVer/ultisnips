# Releasing UltiSnips

Maintainer notes for cutting a new release.

## Steps

1. **Update the ChangeLog.**
   - Rename the `next:` header to `version <X.Y> (DD-Mon-YYYY)`.
   - Add entries for every user-visible change since the previous release.
     Find the cut-off with `git log -1 --format=%h -- ChangeLog`, then
     `git log <last>..HEAD` to enumerate commits.
   - Open a PR for the ChangeLog and merge it before tagging.

2. **Tag and push.**

   ```
   git checkout master && git pull
   git tag -a <X.Y> -m "UltiSnips <X.Y>"
   git push origin <X.Y>
   ```

3. **Create a GitHub Release from the tag.**
   - GitHub UI: Releases → "Draft a new release" → choose the tag. This
     automatically attaches the right files to the release.
   - Title: `UltiSnips <X.Y>`.
   - Notes: the `version <X.Y>` section from `ChangeLog`. GitHub renders
     every newline as a hard break, so convert the hard-wrapped section
     first:

     ```
     ./scripts/release-notes.py <X.Y> > notes.md
     ```

4. **Build the slim vim.org archive.**

   The GitHub source zip exceeds vim.org's upload limit because of the
   demo GIFs under `doc/`. Strip them with:

   ```
   ./scripts/slim-release.py <X.Y>
   ```

   This downloads the GitHub source zip for the tag, removes all GIFs,
   and writes `ultisnips-<X.Y>-vim.zip` in the current directory.

5. **Upload `ultisnips-<X.Y>-vim.zip` to vim.org.**

   https://www.vim.org/scripts/script.php?script_id=2715 → "upload new
   version". Paste the same release notes used for the GitHub Release.

   > **Note (2026-05-10, 4.0):** vim.org's upload form returned
   > "Request Entity Too Large" for every file (even 1 KB), across
   > multiple browsers and incognito sessions. The slim zip is fine —
   > the upload endpoint itself appears broken. 4.0 was therefore
   > **not** uploaded to vim.org. Retry on the next release; if the
   > form is still broken, contact vim.org admins.

   > **Note (2026-12-07, 5.0):** still broken, 5.0 was **not** uploaded
   > to vim.org either. The server limits the request body, and this
   > reproduces without login: a multipart POST to
   > `add_script_version.php` with a file of 160 KB or less is accepted
   > (302 to the login page), 200 KB or more returns 413. The slim zip
   > is 269 KB. Whether a logged-in upload of a small file still fails
   > as it did for 4.0 was not re-tested. Reported as
   > https://github.com/vim/vim/issues/22162; check that issue before
   > retrying. If the limit stays, a runtime-only `tar.gz` of the tag
   > (no tests, Docker files or `uv.lock`) is about 131 KB and would
   > fit under it.
