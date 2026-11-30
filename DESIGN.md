---
version: alpha
name: Cyber Threat Detection Lab — Signal Room
colors:
  primary: '#6CD5F3'
  ground: '#090E15'
  rail: '#0C121A'
  surface: '#101923'
  raised: '#172330'
  line: '#273644'
  text: '#EEF4FA'
  secondary: '#B0BDCD'
  muted: '#91A3B7'
  benign: '#7BDBAC'
  caution: '#F0C281'
  error: '#FFA3A3'
  comparison: '#B5A1F4'
typography:
  body:
    fontFamily: Segoe UI
    fontSize: 14px
    lineHeight: 1.5
rounded:
  panel: 7px
spacing:
  compact: 8px
  normal: 16px
---

## Overview

Signal Room separates a cinematic entry from a compact, read-only research workspace. The landing page fades an original perspective server room into the page ground. Workspace banners use a separate schematic; artwork stays outside tables and charts.

## Colors

Cyan is for interaction and primary chart series. Violet marks comparison series; amber identifies caveats and reference-labeled suspicious records, not a severity prediction. Green is reserved for confirmed availability or benign labels. Never infer severity from a dataset label or service reachability from the presence of files.

## Typography

Use Segoe UI or the system sans for headings, prose and controls. Use monospace and tabular figures for technical values, record identifiers, timestamps and IP addresses.

## Components

The masthead and grouped workspace rail provide stable navigation; the rail becomes an explicit toggle at narrower widths. Keep dense tables within their own scroll regions. Charts and benchmark cards use saved API data; distinguish empty and unavailable states from actual zeros. Standalone entry is `/`; `/#/overview` opens the workspace directly. The existing embedded view defaults to Overview.

## Assets

`frontend/public/art/signal-room.webp` is original procedural artwork rendered by `scripts/render_soc_art.py`. `signal-grid.svg` and `mark.svg` are original local vectors. No reference artwork or remote asset is shipped.
