# Install your terminal GitHub profile

1. Clone your existing profile repository: `git clone https://github.com/zakaryahari/zakaryahari.git`.
2. Extract this ZIP. Copy README.md, assets/, scripts/ and the hidden .github/ folder to the root of the cloned repository. Replace the old README. Existing unrelated files can remain.
3. In the cloned repository, run:

```bash
 git add README.md assets/ scripts/ .github/workflows/activity.yml
 git commit -m "Redesign profile with animated neon terminal"
 git push origin main
```

4. Open https://github.com/zakaryahari (public profile) or the profile repository. The GIF plays automatically when loaded and repeats after a long pause. GitHub/browser caching and reduced-motion settings may affect playback or whether it starts again on navigation. No JavaScript is used or needed. The PNG still image is in assets/hero.png if you prefer a non-animated profile: change hero.gif to hero.png in the README.

## Optional real contribution calendar

The README works immediately without any external image service. Its activity panel initially shows an honest awaiting-first-sync message. To populate it:

- Open your repository's Actions tab, enable workflows if necessary, select **Update terminal contribution graph**, then **Run workflow** on main.
- The workflow uses the repository's built-in GitHub token by default. If the GraphQL user contribution query is denied, you may create a personal access token with the minimum permissions needed to read your own profile (GitHub documents optional classic `read:user` for private contribution counts), add it as a repository Actions secret named `PROFILE_TOKEN`, and rerun. Never paste tokens into the README, source code, or commits. Private contribution visibility depends on your GitHub privacy settings and token permissions.
- The workflow uses its own repository token for committing the PNG. Repository settings must permit workflow content writes. Branch protection can block direct bot pushes. If needed, disable the schedule or adapt the workflow to your required PR process.
- Scheduled refresh is daily at 05:23 UTC, subject to GitHub scheduling and repository inactivity rules. No fake numbers are included. If the workflow fails, the last valid PNG is preserved.
- GitHub's native live contribution graph is also linked directly from the README and appears on your profile.

## Notes

- The hero uses the portrait from the approved green concept; the reference mockup's fictional contribution number and non-functional buttons were not included. The real contact buttons are separate clickable PNGs.
- Project panels are custom illustrations, not app screenshots. Existing project, portfolio and client URLs were preserved from your old README; their current availability is not guaranteed.
- Animated GIF and all local graphics were verified offline. The workflow's renderer is locally tested, but no authenticated GitHub run or push was performed. No secret credentials are bundled.
