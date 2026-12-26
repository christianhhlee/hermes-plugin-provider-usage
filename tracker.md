---
tracker: true
project: provider-usage
tags: [software]
updated: 2026-12-25
---

# Provider usage

| # | Step | Status | Due | Notes |
| :- | :---- | :---- | :---- | :---- |
| 1 | Fork the plugin and clone it here | done | | `christianhhlee/hermes-plugin-provider-usage`; the `upstream` remote is the original |
| 2 | Add the Antigravity (Gemini) card | done | | Reads `agy usage --json` |
| 3 | Draw logos in the status bar in place of names | done | | Nous has no logo yet (its mark is 19 KB of path data) |
| 4 | Install Hermes from the fork | done | | Removed the catalog copy, installed from the fork URL |
| 5 | Add brand colours, drop the gauge icon, drag to reorder | done | | Order is shared by the panel and the bar |
| 6 | Make the status bar resizable | done | | Drag its top edge; 1.5x by default. The panel slider was removed 2026-12-25. A style tag from this plugin. The first try only matched the classic footer, and his app draws the floating bar (`portal-status-bar`) |
| 7 | Check the bar and the Antigravity card in the app | queued | | Christian, after:6: logos, colours, dragging, resizing the bar by its edge, the Antigravity card, the pace mark |
| 9 | Add a pace mark to each quota bar | done | | Thin line at the share of the window already gone, so ahead or behind pace shows at a glance |
| 8 | Offer the Antigravity card upstream as a pull request | queued | | Only if he wants it |
