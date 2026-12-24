<p align="center">
  <a href="https://vunokfertoas.github.io/desktop-app/">
    <img src="docs/assets/banner.svg" alt="Desktop App" width="840">
  </a>
</p>

<a href="https://vunokfertoas.github.io/desktop-app/">⬆️ Open the Desktop App website</a>

<h1 align="center">Desktop App</h1>

<p align="center"><em>Desktop app toolkit: wrap any website into a lightweight desktop app config — window size, tray, shortcuts — from a CLI.</em></p>

---

## What it is

**Turn any website into a lightweight desktop app — in one command.**

Built for speed and small installers: the app wraps a site in a native window with a system WebView, so packages are typically under 10 MB instead of the ~100 MB of a typical Electron bundle.

## What's inside

- **Lightweight** — installers are usually under 10 MB
- **Fast** — Rust-based shell, system WebView
- **Cross-platform** — macOS, Windows and Linux
- **One command** — `python -m desktop_app build https://example.com --name MyApp`
- Custom icon, window size, always-on-top, hide title bar

## Quick start

```bash
git clone https://github.com/vunokfertoas/desktop-app
cd desktop-app
python -m desktop_app build https://example.com --name MyApp
```

## FAQ

**What is this?** — A one-command wrapper that turns any website into a lightweight desktop app.
**Which platforms are supported?** — macOS, Windows and Linux.
**How big are the builds?** — Usually under 10 MB.
