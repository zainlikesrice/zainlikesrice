<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/night.svg">
  <img src="./assets/range.svg" width="100%" alt="Zain M · @zainlikesrice · mountain ridges and a marker showing how far through the year we are">
</picture>

<picture>
  <source media="(max-width: 700px)" srcset="./assets/work-0-small.svg">
  <img src="./assets/work-0.svg" width="100%" alt="I’m Zain, a computer science student at Colorado School of Mines. I build full-stack software in Python and JavaScript for Mines Formula, our student Formula SAE team.">
</picture>

**Merged pull requests** · [Installer distribution](https://github.com/Mines-Formula/MFHome/pull/20) · [Background indexing](https://github.com/Mines-Formula/FSAE-MCP-Servers/pull/2)

<picture>
  <source media="(max-width: 700px)" srcset="./assets/work-1-small.svg">
  <img src="./assets/work-1.svg" width="100%" alt="Dyno web application Python  /  JavaScript We use a dynamometer, or dyno, to measure how the car performs in the shop. I migrated the terminal interface to the web so the entire team could access it through our portal. The app displays live engine and roller speeds. Operators can see whether the controller accepted a command, rejected it or timed out. I added calibration history and a searchable library of vehicle setups. The Python backend checks for duplicate names and invalid values before saving a new version.">
</picture>

[![Dyno · Live instruments and run status with the test stand idle.](./assets/dyno.jpg)](./assets/dyno.jpg)

*Dyno · Live instruments and run status with the test stand idle.*

[![System Controls · Run setup and calibration before a test.](./assets/controls.jpg)](./assets/controls.jpg)

*System Controls · Run setup and calibration before a test.*

<picture>
  <source media="(max-width: 700px)" srcset="./assets/work-2-small.svg">
  <img src="./assets/work-2.svg" width="100%" alt="MFDownloads Python  /  Flask  /  Jinja Each software release used to mean sending a new installer to the entire team. I built a self-service download page so teammates can always use the same link and check the version before downloading. My updater can follow stable GitHub releases or keep a specific version available. It verifies each installer before an atomic file replacement, so a failed update leaves the working download intact.">
</picture>

[View merged PR #20 on GitHub](https://github.com/Mines-Formula/MFHome/pull/20)

<picture>
  <source media="(max-width: 700px)" srcset="./assets/work-3-small.svg">
  <img src="./assets/work-3.svg" width="100%" alt="Team wiki search Python  /  MCP  /  AI integrations I built a read-only Model Context Protocol (MCP) server so teammates can search our engineering wiki from their coding assistant without knowing which page to open. I added background indexing to keep searches from triggering a full rebuild. I packaged the same tools as plugins for Codex and Claude Code and an extension for Gemini CLI. Each package handles the connection setup, and we can add tools to the shared server as the team’s needs grow. The client packages are in review.">
</picture>

[View merged PR #2 on GitHub](https://github.com/Mines-Formula/FSAE-MCP-Servers/pull/2)

<picture>
  <source media="(max-width: 700px)" srcset="./assets/work-4-small.svg">
  <img src="./assets/work-4.svg" width="100%" alt="Dyno firmware testing GitHub Actions  /  Python  /  GCC The dyno’s controller runs firmware that operates the test stand. I automated the existing firmware tests so reviewers get results whenever a pull request opens, reopens or receives new commits. New pushes cancel outdated runs. If one test fails, the others still run, and reviewers get a single summary with logs for each failure.">
</picture>

<picture>
  <source media="(max-width: 700px)" srcset="./assets/work-5-small.svg">
  <img src="./assets/work-5.svg" width="100%" alt="Testing and deployment Docker  /  GitHub Actions My teammates and I built CI/CD workflows for MFHome, our team portal, and the telemetry pipeline that converts raw sensor messages from the car into measurements engineers can analyze. We packaged services in Docker containers and used GitHub Actions to test proposed changes and deploy merged updates automatically.">
</picture>

<picture>
  <source media="(max-width: 700px)" srcset="./assets/work-6-small.svg">
  <img src="./assets/work-6.svg" width="100%" alt="MFGames JavaScript  /  SQLite  /  CSS I built a game hub that other teammates can contribute to. I started with a multiplayer guessing game and MFlap, a custom take on Flappy Bird. More games are planned. I replaced MFlap’s browser-only personal best with a shared high score. An atomic SQLite update keeps the higher score even when two players finish at the same time.">
</picture>

<picture>
  <source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/zainlikesrice/zainlikesrice/refs/heads/main/assets/period-small.svg?v=20261226-64-36-7">
  <img src="https://raw.githubusercontent.com/zainlikesrice/zainlikesrice/refs/heads/main/assets/period.svg?v=20261226-64-36-7" width="100%" alt="Mines Formula since Sep 2026 · Updated Dec 26, 2026 · 64 commits · 36 PRs opened · 7 PRs reviewed">
</picture>

<details>
<summary>Text version and pull request links</summary>

I’m Zain, a computer science student at **Colorado School of Mines**. I build **full-stack software** in Python and JavaScript for **Mines Formula**, our student Formula SAE team.

**Dyno web application** · Python  /  JavaScript

We use a dynamometer, or dyno, to measure how the car performs in the shop. I **migrated the terminal interface to the web** so the entire team could access it through our portal. The app displays live engine and roller speeds. Operators can see whether the controller accepted a command, rejected it or timed out.

I added **calibration history** and a searchable library of vehicle setups. The Python backend checks for duplicate names and invalid values before saving a new version.

**MFDownloads** · Python  /  Flask  /  Jinja

Each software release used to mean sending a new installer to the entire team. I built a **self-service download page** so teammates can always use the same link and check the version before downloading.

My updater can follow stable GitHub releases or keep a specific version available. It verifies each installer before an **atomic file replacement**, so a failed update leaves the working download intact.

[Read the merged pull request](https://github.com/Mines-Formula/MFHome/pull/20)

**Team wiki search** · Python  /  MCP  /  AI integrations

I built a read-only **Model Context Protocol (MCP) server** so teammates can search our engineering wiki from their coding assistant without knowing which page to open. I added **background indexing** to keep searches from triggering a full rebuild.

I packaged the same tools as plugins for **Codex** and **Claude Code** and an extension for **Gemini CLI**. Each package handles the connection setup, and we can add tools to the shared server as the team’s needs grow. The client packages are in review.

[Read the merged pull request](https://github.com/Mines-Formula/FSAE-MCP-Servers/pull/2)

**Dyno firmware testing** · GitHub Actions  /  Python  /  GCC

The dyno’s controller runs firmware that operates the test stand. I **automated the existing firmware tests** so reviewers get results whenever a pull request opens, reopens or receives new commits.

New pushes cancel outdated runs. If one test fails, the others still run, and reviewers get a **single summary** with logs for each failure.

**Testing and deployment** · Docker  /  GitHub Actions

My teammates and I built **CI/CD workflows** for MFHome, our team portal, and the telemetry pipeline that converts raw sensor messages from the car into measurements engineers can analyze.

We packaged services in **Docker containers** and used **GitHub Actions** to test proposed changes and deploy merged updates automatically.

**MFGames** · JavaScript  /  SQLite  /  CSS

I built a game hub that other teammates can contribute to. I started with a **multiplayer** guessing game and MFlap, a custom take on Flappy Bird. More games are planned.

I replaced MFlap’s browser-only personal best with a shared high score. An **atomic SQLite update** keeps the higher score even when two players finish at the same time.

**Mines Formula since Sep 2026 · Updated Dec 26, 2026 · 64 commits · 36 PRs opened · 7 PRs reviewed**

Includes verified team activity through Dec 23, 2026 and public team contributions since then.

</details>
