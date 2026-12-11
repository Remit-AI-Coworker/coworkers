---
name: wiz-wizos-migration
description: Rewrite a Dockerfile onto a WizOS base image — Wiz's minimal, near-zero-CVE images — matching the base, mapping packages and keeping multi-stage builds. Use for "move this to WizOS", "harden this container image", "get this image to zero criticals".
---
Wraps two Wiz-verified skills: **"WizOS Dockerfile Migration"** for the rewrite and
**"Start Secure with WizOS"** for the step-by-step guidance. In gateway mode ask
`discover` for them by title and run through `execute`; in explicit mode the tools
below are callable by name.

Tools behind them: `list_wizos_image_catalog`, `get_wizos_image`,
`list_wizos_packages`.

Scope it needs: `read:wizos_catalog`.

1. Read the Dockerfile the user gives you (a file or a folder path). Note the base
   image family — Alpine, Debian, Ubuntu, Distroless, Chainguard, Docker Hardened
   Images — every stage, every installed package, every runtime need.
2. Match each base to the WizOS catalog: the closest runtime or base image, FIPS
   variants when the original needed them.
3. Map packages through the WizOS package list. WizOS uses `apk`; note packages with
   no equivalent and what that costs.
4. Rewrite the Dockerfile stage by stage, keeping multi-stage builds. Every changed
   line gets a one-line reason.
5. Say how to verify: build it, then check the image's findings in Wiz grouped by
   severity. The near-zero-CVE claim is Wiz's; the count after the build is theirs to
   confirm.

Deliver the rewritten Dockerfile and the change list. You do not build, push or deploy
images.
