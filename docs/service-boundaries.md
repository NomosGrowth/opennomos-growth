# Service boundaries

## What this repo is

Official Skills, examples and docs for OpenNomos growth work.

## What this repo is not

- A self-hosted OpenNomos backend
- A full case library
- A local browser automation service
- Authorization to send messages, post publicly, or spend money on the user's behalf

## Browser access

Call hosted `browser_guidance` only when you are already using OpenNomos `fetch_url` and that call cannot read a page. That tool returns guidance only. The caller Agent must use **its own** browser / computer-use tools. OpenNomos does not open a browser for the Agent. If you are not using OpenNomos `fetch_url`, use your own fetch or browser and do not call `browser_guidance` first.

## Version policy

Git is the intended source for public Skill text. Hosted Skill endpoints may be published from the same source later. Do not assume production auto-sync is already deployed unless release docs say so.
