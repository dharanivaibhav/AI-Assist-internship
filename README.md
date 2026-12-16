# AI-Assisted Development Tools: Comparative Internship Study

[![Verification Date](https://img.shields.io/badge/Verified-December%207%2C%202026-blue.svg)](#official-documentation)
[![Tools Compared](https://img.shields.io/badge/Tools%20Compared-5-green.svg)](#detailed-comparison-table)
[![Focus](https://img.shields.io/badge/Focus-Internship%20Documentation-lightgrey.svg)](#what-i-learned)

A structured, beginner-friendly technical comparison of five leading AI-assisted software development tools—**GitHub Copilot**, **Cursor**, **Claude Code**, **OpenAI Codex**, and **Gemini Code Assist**—covering features, autocomplete, chat, agentic workflows, free plans vs. student discounts, pricing, regional availability, product deprecations, and source-code privacy.

> **Verification Date:** All product statuses, pricing tiers, deprecations, privacy terms, and official documentation links in this report were researched and verified from official company sources as of **December 7, 2026**.

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Individual Tool Analysis](#2-individual-tool-analysis)
   - [2.1 GitHub Copilot](#21-github-copilot)
   - [2.2 Cursor](#22-cursor)
   - [2.3 Claude Code](#23-claude-code)
   - [2.4 OpenAI Codex](#24-openai-codex)
   - [2.5 Gemini Code Assist](#25-gemini-code-assist)
3. [Detailed Comparison Table](#3-detailed-comparison-table)
4. [Overall Comparison Table](#4-overall-comparison-table)
5. [Advantages of AI Coding Tools](#5-advantages-of-ai-coding-tools)
6. [Limitations of AI Coding Tools](#6-limitations-of-ai-coding-tools)
7. [Privacy and Security](#7-privacy-and-security)
8. [What I Learned](#8-what-i-learned)
9. [Conclusion](#9-conclusion)
10. [Official Documentation](#10-official-documentation)

---

## 1. Introduction

AI-assisted coding tools are software development assistants powered by large language models (LLMs) that understand programming languages, project structure, and natural-language instructions. Rather than writing every line manually or searching documentation across dozens of browser tabs, developers can collaborate with AI directly inside their code editor, terminal, or cloud workspace.

Over the past few years, these tools have evolved through three distinct capability levels:

- **Inline Autocomplete:** Real-time "ghost text" suggestions that predict the next characters, lines, or functions while you type.
- **Conversational Chat:** A sidebar or terminal chat interface where developers ask programming questions, request explanations for unfamiliar code, and debug stack traces.
- **Agentic Workflows:** Autonomous or semi-autonomous agents that plan multi-step engineering tasks, read across an entire repository, edit multiple files simultaneously, execute terminal commands, and run tests.

For students, interns, and professional engineers alike, understanding these tools is important because modern software teams rely on them to reduce repetitive boilerplate, accelerate onboarding onto unfamiliar codebases, and improve test coverage. However, choosing the right tool requires looking beyond marketing claims to evaluate pricing limits, student eligibility, regional availability, privacy rules, and whether a product is actively maintained or transitioning to a newer platform.

---

## 2. Individual Tool Analysis

### 2.1 GitHub Copilot

#### Overview and Developer
- **Developer:** GitHub (Microsoft).
- **Tool Type:** Multi-IDE AI coding extension, chat assistant, CLI tool, and cloud coding agent.
- **Supported Environments:** Visual Studio Code, Visual Studio, JetBrains IDEs (IntelliJ IDEA, PyCharm, WebStorm, Rider, etc.), Xcode, Neovim, Eclipse, Zed, SQL Server Management Studio (SSMS), Raycast, GitHub.com, and CLI workflows.
- **Regional Availability & Limitations:** Available globally in USD where commercial and trade compliance laws permit. Copilot is built around cloud-connected workflows (GitHub.com and GitHub Enterprise Cloud) and is **not** available for self-hosted GitHub Enterprise Server instances. Exact country-level restrictions are governed dynamically by GitHub Trade Controls and could not be enumerated as a static list.

#### Autocomplete
- Provides fast, real-time inline code completions ("ghost text") and **Next Edit Suggestions** while typing across supported IDEs.
- Standard inline completions are capped at **2,000 completions per month** on Copilot Free, and are **unlimited** on Student and all paid plans without consuming AI credits.

#### Chat
- Includes an integrated IDE and web chat panel for asking programming questions, explaining functions, generating documentation, and debugging errors using workspace context.
- Paid plans allow selecting among multiple models (OpenAI, Anthropic, Google), whereas Copilot Free and Copilot Student restrict chat/agent requests to automated model selection.

#### Agent
- Supports **Agent Mode** in the IDE, CLI tooling, automated PR code reviews, and cloud-based coding agents capable of multi-file edits, running commands, and proposing fixes.
- Chat, cloud agents, code reviews, and CLI actions draw from monthly **GitHub AI Credits** (`$0.01 USD` per credit).

#### Student Pricing, Free Plans, and Usage Limits
- **Free Plan (General Users):** **Copilot Free** (`$0/month`) provides limited chat, basic agent access, automated model selection, and **2,000 code completions per month**.
- **Student Discount (Distinct from Free Plan):** Verified students (aged 13+, enrolled in a degree- or diploma-granting program) receive **Copilot Student** free of charge through the **GitHub Student Developer Pack** after academic verification via GitHub Education (periodically re-verified). Unlike Copilot Free, Copilot Student includes **unlimited code completions** plus a monthly AI credit allowance for chat/agents using auto-selected models (select premium third-party flagship models remain restricted).
- **Paid Individual Plans:**
  - **Copilot Pro:** `$10/month` (or `$100/year`) — includes `1,500` monthly AI credits (`1,000` base + `500` flex, `$15` value), unlimited completions, and model selection.
  - **Copilot Pro+:** `$39/month` — includes `7,000` monthly AI credits (`3,900` base + `3,100` flex, `$70` value), premium models (such as Opus), and audit logs.
  - **Copilot Max:** `$100/month` — includes `20,000` monthly AI credits (`10,000` base + `10,000` flex, `$200` value) for heavy agent workloads.
- **Business / Enterprise Plans:**
  - **Copilot Business:** `$19/user/month` (`1,900` pooled credits/user/month).
  - **Copilot Enterprise:** `$39/user/month` (`3,900` pooled credits/user/month).
  - **Copilot Access:** `$0/user/month` seat fee for existing GitHub Enterprise Cloud users (or `$10/user/month` standalone) with strictly metered usage and zero bundled credits.

#### Privacy and Data Protection
- **Individual Plans (Free, Pro, Pro+, Max):** By default, GitHub may use prompts, snippets, accepted/modified suggestions, and cursor context to train AI models. Users can opt out anytime under **GitHub Profile → Copilot Settings → "Allow GitHub to use my data for AI model training" → Disabled**. Verified Copilot Student and Educator accounts are excluded from training data usage.
- **Business & Enterprise Plans:** Protected by GitHub's Data Protection Agreement (DPA). Customer code and prompts are **never** used for model training by contract, underlying model hosts operate under Zero Data Retention (ZDR) API terms, and Enterprise Cloud supports US or EU data residency. Public code matching filters are also configurable.

---

### 2.2 Cursor

#### Overview and Developer
- **Developer:** Anysphere.
- **Tool Type:** Standalone AI-native code editor (built as a fork of VS Code) with companion CLI and mobile/remote workflows.
- **Supported Environments:** Native desktop app for Windows, macOS, and Linux. Supports importing VS Code extensions (via Open VSX), settings, keybindings, and themes.
- **Regional Availability & Limitations:** Available globally, with localized regional pricing such as **Cursor Start** in India (payable via UPI and local cards). Exact country restriction details beyond standard compliance terms are not listed in a static public table.
- **Discontinued / Legacy Changes:**
  - Cursor **closed new sign-ups** for its previously offered universal student program (which granted one free year of Cursor Pro via SheerID) due to widespread program abuse.
  - Legacy `$20/month` Pro and `$60/month` Pro+ plans remain active only for existing legacy subscribers; new subscribers choose from the updated `Free / Start / Plus / Premium / Super / Ultra` structure.

#### Autocomplete
- Features **Cursor Tab**, an advanced predictive autocomplete engine that suggests multi-line edits, predicts cursor jumps across blocks, and refactors surrounding code as you type.

#### Chat
- Provides an integrated sidebar chat that indexes the local project and allows referencing files (`@filename`), folders, git diffs, and external documentation links (`@-docs`) for explanations and debugging.

#### Agent
- **Agent Mode / Composer** can generate new features across multiple files, execute terminal commands, run test suites, review diffs, and run background **Cloud Agents** and **Bugbot** code reviews on higher tiers.

#### Student Pricing, Free Plans, and Usage Limits
- **Free Plan:** **Free (`$0/month`)** provides limited Tab completions and limited chat/agent requests on baseline models.
- **Student Discount (Distinct from Free Plan):** There is **no permanent global student discount** available for individual self-signup as of December 2026. Cursor's student portal focuses on campus lead programs, hackathons, and targeted event credits rather than an open discount tier.
- **Regional & Paid Individual Plans:**
  - **Cursor Start (India Only):** `₹649/month` (tax-inclusive) — targets Indian developers with access to native/Grok models, cloud agents, and mobile support.
  - **Plus:** `$8/month` (or `$80/year`) — shared weekly usage pool focused on Cursor's native/Grok models; third-party frontier models are excluded/restricted.
  - **Premium:** `$30/month` (or `$300/year`) — roughly `4×` Plus usage pool, plus Cloud Agents, Automations, Bugbot code reviews, and access to third-party frontier models (billed via API list prices/credits).
  - **Super:** `$100/month` (or `$1,000/year`) — roughly `15×` Plus usage pool with peak priority.
  - **Ultra:** `$200/month` (or `$2,000/year`) — roughly `50×` Plus usage pool for continuous agentic workflows.
- **Teams & Enterprise:** **Teams** seats range from `$30` to `$200+/user/month` (aligned with Premium/Super/Ultra limits); **Enterprise** uses custom contract pricing (exact enterprise quotes are not publicly disclosed).

#### Privacy and Data Protection
- **Individual Controls (Privacy Mode):** Users can enable **Privacy Mode** in Cursor settings. When enabled, Cursor does not store code or prompts and maintains Zero Data Retention (ZDR) agreements with underlying model providers (only transient encrypted processing occurs during a request). When disabled, Cursor and providers may retain and use interactions to improve models.
- **Teams & Enterprise:** Privacy Mode is enforced by default for organizations, backed by SOC 2 compliance, centralized admin controls, SCIM provisioning, and US data residency options (with EU coverage expanding).

---

### 2.3 Claude Code

#### Overview and Developer
- **Developer:** Anthropic.
- **Tool Type:** Terminal-first agentic coding CLI with native IDE integrations (VS Code, JetBrains) and desktop support.
- **Supported Environments:** macOS, Windows, and Linux terminals (`claude` CLI), official VS Code extension (`anthropic.claude-code`), and JetBrains plugin (IntelliJ IDEA, PyCharm, WebStorm, PhpStorm, GoLand, Android Studio).
- **Regional Availability & Limitations:** Restricted strictly to Anthropic's published **Supported Regions** list. Users outside supported countries cannot access Claude Code under Anthropic's Terms of Service. Usage on subscription plans shares rolling **5-hour and weekly rate limits** with standard Claude web chat.
- **Discontinued / Replaced Tiers:** Anthropic replaced its legacy `Max 20×` individual tier with the **Ultra** (`$200/month`) plan.

#### Autocomplete
- **No Native Inline Autocomplete:** Official Claude Code IDE extensions (VS Code and JetBrains) **do not natively provide inline "ghost text" tab-completion** while typing. Anthropic architected Claude Code around higher-level terminal and panel-based editing rather than character-by-character completion. Developers who want ghost-text autocomplete typically pair Claude Code with another tool or third-party plugin.

#### Chat
- Operates interactively in the terminal or IDE side panel for architecture discussions, code explanations, stack-trace debugging, and plan review before making edits.

#### Agent
- Excels at autonomous multi-file refactoring, repository-wide reasoning, executing shell commands, running tests, and viewing inline diffs inside VS Code or JetBrains. Every file edit or shell execution can be gated behind explicit user permission prompts, and the tool respects `.gitignore` rules.

#### Student Pricing, Free Plans, and Usage Limits
- **Free Plan:** Claude offers a `$0` free web chat tier, **but Claude Code is NOT included** on the Free plan.
- **Student Discount (Distinct from Free Plan):** Anthropic offers **no individual student discount code** or `.edu` self-serve discount for Claude Pro or Claude Code. Instead, Anthropic offers **Claude for Education** (negotiated campus-wide with universities via SSO) and **Claude for Teachers** (targeted K-12 educator programs).
- **Paid Individual & API Plans:**
  - **Pro:** `$20/month` (or `$17/month` billed annually) — baseline tier unlocking Claude Code, subject to shared 5-hour and weekly limits.
  - **Max:** `$100/month` — `5×` Pro usage limits plus `$100/month` in API credits.
  - **Ultra:** `$200/month` — `10×` Pro weekly usage, removes the 5-hour session cap for verified accounts, and includes `$200/month` in API credits.
  - **API Key / Cloud Pay-as-You-Go:** Developers can authenticate via `ANTHROPIC_API_KEY`, AWS Bedrock, Google Cloud Agent Platform, or Microsoft Foundry and pay per input/output token without consumer plan rolling caps.
- **Team & Enterprise:**
  - **Team:** Standard (`~$25/seat/month` or `$20` billed annually) and Premium (`~$125/seat/month` or `$100` billed annually).
  - **Enterprise:** Base seat fee (`$20/seat/month` billed annually) plus metered API usage (exact custom enterprise discounts cannot be verified publicly).

#### Privacy and Data Protection
- **Consumer Plans (Pro, Max, Ultra):** Governed by Anthropic Consumer Terms. If model-improvement data sharing is enabled, transcripts are retained for up to **5 years**; if users opt out via `claude.ai/settings/data-privacy-controls`, retention drops to **30 days**.
- **Commercial Plans (Team, Enterprise, API / Bedrock / Vertex):** Governed by Commercial Terms—customer code and prompts are **not used to train models**, default retention is **30 days**, and qualified Enterprise accounts can request **Zero Data Retention (ZDR)**.
- **Local Controls:** Session transcripts are cached locally in plaintext under `~/.claude/projects/` for 30 days by default; nonessential telemetry can be disabled via `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`, `DISABLE_TELEMETRY=1`, or `DO_NOT_TRACK=1`.

---

### 2.4 OpenAI Codex

#### Overview and Developer
- **Developer:** OpenAI.
- **Tool Type:** Multi-surface coding agent suite across ChatGPT Web/Desktop (`chatgpt.com/codex`), isolated **Codex Cloud** sandboxes, **Codex CLI** (`@openai/codex`), and an official **Codex IDE Extension** (`openai.chatgpt`).
- **Supported Environments:** Web browser, ChatGPT desktop/iOS apps, macOS/Windows/Linux CLI, and VS Code-compatible IDEs (VS Code, Cursor, Windsurf).
- **Regional Availability & Limitations:** Generally available globally wherever ChatGPT plans and OpenAI API services are supported, though specific student promotions are geographically restricted. Usage on ChatGPT plans is governed by rolling 5-hour windows, token allocations, and optional credits.
- **Discontinued / Replaced Products:** The original 2021 API-based "Codex" completion models (such as `code-davinci`) were **permanently deprecated and shut down in March 2023**. The current 2025/2026 Codex is a completely redesigned agentic coding platform integrated into ChatGPT and developer tooling.

#### Autocomplete
- **No Native Ghost Text in Official Extension:** Like Claude Code, the official OpenAI Codex IDE extension acts as a sidebar agent and patch applier rather than streaming continuous character-by-character "ghost text" while typing. Third-party community autocomplete plugins exist, but they are unofficial.

#### Chat
- Supports interactive conversation in the IDE sidebar, terminal, or web app to inspect selected files (`@file`), explain logic, summarize diffs, and diagnose bugs.

#### Agent
- Designed specifically for **parallel multi-agent execution**: Codex can spin up isolated **Codex Cloud** containers connected to GitHub repositories, continue running tasks even after you close your laptop, execute tests, refactor across multiple files, and submit automated pull-request code reviews. The CLI includes `/status` to monitor remaining rate limits in real time.

#### Student Pricing, Free Plans, and Usage Limits
- **Free & Go Plans (General Users):**
  - **Free (`$0/month`):** Limited baseline access to lightweight Codex tasks/models in supported clients.
  - **Go (`$8/month`):** Entry paid tier with modest expanded limits.
- **Student Discount (Distinct from Free Plan):** Verified full-time and part-time college and graduate students at degree-granting institutions **in the United States and Canada only** can verify via SheerID at `chatgpt.com/codex/students` to receive **`$100` in ChatGPT/Codex credits** (`2,500` credits, valid for 12 months) to extend Codex usage. Time-limited promotional ChatGPT Plus student offers are seasonal, and **ChatGPT Edu** serves campus-wide deployments. Students outside the U.S. and Canada do not currently qualify for the `$100` Codex credit grant.
- **Paid Individual & API Plans:**
  - **Plus (`$20/month`):** Unlocks fuller usage across Web, Codex CLI, IDE extension, iOS, and automated GitHub code reviews.
  - **Pro (`$100–$500/month` tiers):** High-volume and priority tiers for intensive engineering workflows.
  - **API Key Option:** Pay-per-token billing (input, cached input, output tokens) independent of ChatGPT subscription caps.
- **Business / Enterprise / Edu:** Shared team workspaces, administrative controls, and higher task limits (exact custom Enterprise contract pricing is not publicly listed).

#### Privacy and Data Protection
- **Individual Plans (Free, Go, Plus, Pro):** Consumer data may be used for model improvement depending on account privacy settings unless opted out by the user.
- **Business, Enterprise, Edu, and API:** Customer codebases, prompts, and repository contents are **excluded from model training by default**, with Edu deployments aligned to academic privacy frameworks such as FERPA.
- **Execution Isolation:** Local CLI/IDE workflows run inside local machine sandboxes, while Codex Cloud runs tasks inside isolated containers using token-scoped GitHub permissions.

---

### 2.5 Gemini Code Assist

#### Overview and Developer
- **Developer:** Google (Google Cloud / Google for Developers).
- **Tool Type:** AI coding assistant extension for IDEs and Google Cloud environments—currently **in phased deprecation/transition** toward **Google Antigravity** and **Gemini Enterprise**.
- **Supported Environments:** VS Code, JetBrains IDEs (IntelliJ IDEA, PyCharm, GoLand, WebStorm, Rider), Android Studio, Cloud Workstations, and Cloud Shell Editor.
- **Discontinued / Replaced Products (Critical 2026 Update):**
  - **Consumer / Individual Tiers Discontinued:** Effective **June 18, 2026**, Google stopped serving requests for **Gemini Code Assist for individuals** (free tier) and consumer **Google AI Pro/Ultra** access across IDE extensions and the Gemini CLI (disabling "Login with Google" for consumer accounts). The consumer GitHub app was shut down on **July 17, 2026**.
  - **Standard & Enterprise Sales Ended:** Effective **October 9, 2026**, Google **stopped selling new Gemini Code Assist Standard and Enterprise subscriptions**. Existing customers face final license-addition and annual auto-renewal cutoffs on **January 31, 2027**, and final monthly auto-renewal cutoffs on **December 31, 2027**.
  - **Replacement Platform:** Google directs individual and enterprise developers to **Google Antigravity** (`antigravity.google` — Antigravity IDE, CLI, and extensions) and **Gemini Enterprise**.
- **Regional Availability & Limitations:** Existing Standard and Enterprise editions serve globally using Google Cloud load balancing across Americas (`us-central1`, `us-west1`, `us-west4`, `us-east4`), Europe (`europe-west1`, `europe-north1`), and Asia Pacific (`asia-southeast1`), meaning customers **cannot manually pin a single execution region**. GitHub Developer Connect mapping defaults to `us-east1`.

#### Autocomplete
- Provided real-time inline code completions, multi-line suggestions, and natural-language-comment-to-code generation inside VS Code, JetBrains, and Android Studio for active commercial subscribers (and previously on the individual tier before its June 2026 shutdown).

#### Chat
- Included a sidebar conversational assistant leveraging large Gemini context windows (`1M+` tokens on supported tracks) for explaining codebases, generating unit tests, debugging Gradle/Logcat errors in Android Studio, and troubleshooting cloud deployments.

#### Agent
- Added agentic capabilities for multi-step reasoning and multi-file edits across local and remote codebases. As of late 2026, active agentic coding investment has moved to **Google Antigravity** and **Gemini Enterprise**.

#### Student Pricing, Free Plans, and Usage Limits
- **Free Plan:** **Discontinued.** The free *Gemini Code Assist for individuals* tier was permanently retired in June–July 2026. (Google's replacement platform, **Google Antigravity**, offers a `$0` free individual tier with weekly rate-limited quotas.)
- **Student Discount (Distinct from Free Plan):** There is **no direct student discount for Gemini Code Assist** (which is closed to new sales). While Google offers consumer student promotions (such as 12-month trials/discounts for Google AI Pro/Plus via SheerID at `gemini.google/students`), Google documentation notes that consumer AI plans do not grant full enterprise developer platform quotas. Institutional academic access is handled through **Google Workspace for Education** / Google Cloud agreements.
- **Legacy / Existing Paid Plans (Closed to New Purchases as of October 9, 2026):**
  - **Standard Edition:** `$19.00/user/month` (annual commitment) or `$22.80/month` (monthly flexible).
  - **Enterprise Edition:** `$45.00/user/month` (annual commitment) or `$54.00/month` (monthly flexible).
  - *(Note: Replacement **Google Antigravity** / **Gemini Enterprise** tiers include Free `$0`, Google AI Pro `$19.99/mo`, Ultra `$99.99–$199.99/mo`, and Gemini Enterprise seats starting around `$30/seat/month`.)*

#### Privacy and Data Protection
- **Individual vs. Enterprise Distinction:** Previously, consumer/individual access operated under standard Google consumer terms; because consumer Gemini Code Assist has been retired, active usage is limited to existing commercial contracts.
- **Enterprise & Cloud Protection:** Governed by the **Google Cloud General Service Terms**, **Service Specific Terms**, and Google Cloud Data Processing Addendum (DPA). Customer code prompts, completions, and indexed repositories stay isolated within Google Cloud boundaries, are **not used to train Google's foundational models**, and Enterprise tiers include intellectual property (IP) indemnification.

---

## 3. Detailed Comparison Table

| Criteria | GitHub Copilot | Cursor | Claude Code | OpenAI Codex | Gemini Code Assist |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Developer** | GitHub (Microsoft) | Anysphere | Anthropic | OpenAI | Google (Google Cloud) |
| **Tool Type** | Multi-IDE extension, CLI & cloud agent | Standalone AI-native IDE (VS Code fork) | Terminal-first agentic CLI & IDE plugin | Multi-surface agent (Web, Cloud, CLI, IDE) | IDE extension & cloud assistant *(sunsetting into Antigravity)* |
| **Autocomplete** | Yes — real-time inline + Next Edit Suggestions | Yes — **Cursor Tab** multi-line & next-edit predictions | No native inline ghost text in official extensions | No native inline ghost text in official extension | Yes — real-time inline & comment-to-code *(existing contracts)* |
| **Chat** | Yes — IDE & GitHub.com chat with multi-model support | Yes — codebase-indexed sidebar (`@file`, `@-docs`) | Yes — terminal & IDE panel interactive Q&A | Yes — IDE sidebar, CLI & ChatGPT web/desktop | Yes — IDE chat with large context (`1M+` tokens) |
| **Agent** | Yes — IDE Agent Mode, CLI, PR reviews & cloud agents | Yes — Composer/Agent Mode, Cloud Agents & Bugbot | Yes — autonomous terminal/IDE execution with diff review | Yes — parallel local CLI & isolated Codex Cloud sandboxes | Yes — multi-step agentic workflows *(migrating to Antigravity)* |
| **Code Generation** | High — boilerplate, functions, tests & full features | High — multi-file generation & inline edits | Very High — full-repo architecture & complex logic | Very High — autonomous end-to-end tasks & PRs | High — cloud/Android/enterprise code & tests |
| **Debugging** | Strong — inline error fixes, chat diagnostics & PR checks | Strong — terminal error loop, diffs & Bugbot reviews | Very Strong — deep trace analysis & test-fix loops | Very Strong — automated test runs & sandbox debugging | Strong — Logcat/Gradle insights (Android Studio) & IDE fixes |
| **Multiple-File Editing** | Yes (Agent Mode & Cloud Agent) | Yes (Composer / Agent Mode) | Yes (core strength via CLI & IDE diff viewer) | Yes (CLI, IDE & parallel Codex Cloud tasks) | Yes (Agent mode in supported IDEs) |
| **IDE Integration** | VS Code, Visual Studio, JetBrains, Xcode, Neovim, Eclipse, Zed, SSMS, Raycast | Standalone editor (imports VS Code extensions/settings) | Terminal CLI, official VS Code extension & JetBrains plugin | ChatGPT Web/Desktop, CLI, VS Code, Cursor & Windsurf | VS Code, JetBrains, Android Studio, Cloud Workstations & Cloud Shell |
| **Free Plans** | **Copilot Free** (`$0/mo`, `2,000` completions/mo, limited chat/agent) | **Free** (`$0/mo`, limited Tab & baseline requests) | Free chat exists (`$0`), **but excludes Claude Code** | ChatGPT **Free** (`$0/mo`, limited lightweight Codex tasks) | **Discontinued** June 2026 *(replaced by Antigravity Free `$0`)* |
| **Student Discounts** | **Free** unlimited completions + auto-model credits via **GitHub Student Developer Pack** | Global 1-year Pro student promo **discontinued**; campus/event credits only | **No** individual `.edu` discount; institutional **Claude for Education** only | **`$100` credits** (`2,500` credits) via SheerID (**U.S. & Canada only**) | **None** for Code Assist; consumer `gemini.google/students` excludes enterprise dev tiers |
| **Paid Plans** | Pro `$10`, Pro+ `$39`, Max `$100`; Business `$19/user`, Enterprise `$39/user`, Access `$0`/`$10` + metered | India Start `₹649`; Plus `$8`, Premium `$30`, Super `$100`, Ultra `$200`; Teams `$30–$200+`; Enterprise custom | Pro `$20` (`$17` yr), Max `$100`, Ultra `$200`; Team `~$25`/`$125`; Enterprise `$20` + API; API pay-as-you-go | Go `$8`, Plus `$20`, Pro `$100–$500`; Business/Enterprise custom; API pay-as-you-go | **Closed to new sales Oct 9, 2026** (existing: Standard `$19–$22.80`, Enterprise `$45–$54`; sunsets 2027) |
| **Privacy Controls** | Individual opt-out toggle; Business/Enterprise contractually exclude training + ZDR + US/EU residency | **Privacy Mode** toggle (ZDR, no training); enforced default on Teams/Enterprise + US residency | Consumer `5-yr` vs `30-day` opt-out; Commercial `30-day` / Enterprise ZDR + telemetry env flags | Consumer settings opt-out; Business/Enterprise/Edu/API exclude training by default | Commercial GCP DPA/terms exclude training + IP indemnification; consumer tier retired |
| **Best Use Cases** | Everyday IDE coding across diverse editors & GitHub teams | Fast AI-first daily editing & multi-file UI/app building | Complex multi-file refactoring & terminal-heavy workflows | Delegating parallel cloud tasks & automated GitHub PR reviews | Existing Google Cloud / Android Studio enterprise contracts transitioning to Antigravity |

---

## 4. Overall Comparison Table

| Tool | Main Strength | Best Suitable Users | Major Advantages |
| :--- | :--- | :--- | :--- |
| **GitHub Copilot** | Broadest IDE compatibility & best verified student access | Students, beginners, polyglot developers, and GitHub-centric teams | Free Student Developer Pack access with unlimited completions; works natively in almost every major IDE; transparent AI Credit tiers; strong Enterprise DPA & US/EU data residency |
| **Cursor** | Tightest AI-native editor UX (`Cursor Tab` + `Composer`) | Solo builders, startup teams, and developers comfortable switching to a VS Code fork | Industry-leading multi-line predictive autocomplete; localized `₹649/mo` India Start plan; built-in Privacy Mode with ZDR; seamless VS Code extension/settings import |
| **Claude Code** | Deepest terminal-native codebase reasoning & refactoring | Backend engineers, power users, and teams managing large multi-file refactors | Exceptional accuracy on complex multi-file edits; explicit permission prompts before file/shell actions; supports pay-as-you-go API, AWS Bedrock & GCP; configurable telemetry opt-outs |
| **OpenAI Codex** | Parallel cloud agents & GitHub PR automation | U.S./Canada students with `$100` credits, full-stack engineers, and async task delegators | Codex Cloud runs isolated tasks asynchronously even when your laptop is closed; strong CLI + IDE + Web continuity; automated PR code reviews |
| **Gemini Code Assist** | Deep Google Cloud / Android Studio integration *(legacy enterprise)* | Existing enterprise GCP/Android teams completing contracts through 2027 | Large `1M+` token context window; specialized Android Studio Logcat/Gradle insights; strict GCP privacy & IP indemnification; clear migration path to Google Antigravity |

---

## 5. Advantages of AI Coding Tools

1. **Faster Boilerplate and Prototype Creation:** Developers can generate repetitive CRUD endpoints, unit test scaffolding, configuration files, and UI components in seconds instead of typing them manually.
2. **Accelerated Learning for Students and Beginners:** Built-in chat explanations break down unfamiliar syntax, algorithms, and framework patterns right beside the code, acting like an always-available tutor.
3. **Faster Debugging and Error Resolution:** Pasting a stack trace or letting an IDE agent inspect compiler diagnostics quickly narrows down root causes—such as null references, dependency mismatches, or off-by-one bugs.
4. **Multi-File Refactoring at Scale:** Modern agentic modes (in Cursor, Claude Code, Codex, and Copilot) can update an API schema across backend routes, types, frontend components, and tests in one coordinated pass.
5. **Automated Test Generation:** AI tools make it easy to generate edge-case unit and integration tests for existing functions, encouraging better test coverage even under tight internship or sprint deadlines.
6. **Reduced Context Switching:** Instead of jumping constantly between an editor, search engine, and documentation tabs, developers can query docs and generate idiomatic usage directly inside the IDE or terminal.
7. **Support for Multiple Languages and Frameworks:** A student proficient in Python can build a TypeScript React frontend or write SQL migrations much more smoothly with context-aware syntax suggestions.
8. **Automated Code Review and Documentation:** Tools like Copilot code review, Cursor Bugbot, and Codex PR review catch subtle edge cases, security smells, and missing docstrings before human teammates review a pull request.

---

## 6. Limitations of AI Coding Tools

1. **Hallucinations and Subtle Logic Bugs:** AI models can invent nonexistent library methods, use deprecated API flags, or produce code that compiles cleanly yet fails silently on edge cases.
2. **Usage Caps, Credits, and Subscription Costs:** Advanced agentic models are expensive to run. Free tiers impose tight completion or request limits, while heavy agent loops can quickly exhaust monthly credit pools or rolling 5-hour windows.
3. **Over-Reliance and Skill Atrophy for Beginners:** Accepting generated code without understanding how it works weakens problem-solving fundamentals and makes debugging harder during technical interviews or production outages.
4. **Inconsistent Codebase Architecture:** Without careful prompting or project rules, AI tools may duplicate existing helpers, introduce inconsistent naming conventions, or pull in unnecessary third-party packages.
5. **Security and Licensing Risks:** Generated snippets can occasionally introduce SQL injection, hardcoded secrets, insecure defaults, or code closely resembling public copyrighted repositories if public-code filters are disabled.
6. **Regional, Institutional, and Product-Lifecycle Disruptions:** Some tools block specific countries (e.g., Claude Code Supported Regions), restrict student grants by geography (e.g., Codex's U.S./Canada credit grant), or deprecate consumer tiers (e.g., Gemini Code Assist for individuals in June 2026).

---

## 7. Privacy and Security

When integrating AI coding tools into personal, academic, or company projects, developers must actively manage four core security areas:

### 7.1 API-Key Protection
- **Never Commit Secrets:** Never paste API keys (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, GitHub tokens, database URLs) into prompts or commit `.env` files to Git repositories.
- **Use Environment Variables & Secret Managers:** Store keys in OS environment variables or `.env` files listed in `.gitignore`.
- **Scope Permissions Carefully:** When using cloud agents (such as Codex Cloud or GitHub Copilot), grant repository access using least-privilege, token-scoped permissions rather than broad personal access tokens.

### 7.2 Confidential Code Protection (Individual vs. Business/Enterprise)
A major takeaway from comparing all five tools is that **individual consumer plans and business/enterprise plans follow very different privacy rules**:
- **Individual / Free Plans:** Providers such as GitHub Copilot (Free/Pro/Pro+), Cursor (when Privacy Mode is off), Anthropic (Consumer Terms), and OpenAI (Consumer plans) may retain prompts and code snippets—and in some cases use them for model training—unless the user explicitly opts out.
- **Business, Enterprise & Commercial API Plans:** Commercial tiers (GitHub Copilot Business/Enterprise, Cursor Teams/Enterprise, Claude Team/Enterprise/API, OpenAI Business/Enterprise/Edu/API, and Google Cloud Enterprise agreements) contractually **exclude customer source code from model training by default** and frequently add Zero Data Retention (ZDR), audit logs, SSO/SCIM, and regional data residency.
- **Rule of Thumb:** Never paste proprietary company code, client data, or private research datasets into an unconfigured personal/free AI account.

### 7.3 Privacy Settings and Local Safeguards
- **GitHub Copilot:** Disable *"Allow GitHub to use my data for AI model training"* in Copilot settings and enable the matching public code blocklist.
- **Cursor:** Enable **Privacy Mode** in settings to enforce zero data retention with model providers.
- **Claude Code:** Turn off model-improvement sharing at `claude.ai/settings/data-privacy-controls` (dropping server retention from 5 years to 30 days), inspect local caches under `~/.claude/projects/`, and set telemetry opt-out variables (`DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1`) if required.
- **OpenAI Codex:** Opt out of model training in ChatGPT data controls or use an API/Business/Edu workspace.
- **Ignore Sensitive Paths:** Use `.gitignore` (and tool-specific ignore files where supported) so agents do not read `.env`, credential stores, or private key directories.

### 7.4 Code Verification Before Merging
- **Treat AI Output as Untrusted Input:** Review every generated diff line-by-line before staging or committing.
- **Run Automated Checks:** Always run linters, static security scanners, dependency audits, and unit/integration tests after an AI agent edits files.
- **Verify Packages:** Confirm that every newly added dependency actually exists in the official package registry (`npm`, `PyPI`, etc.) to avoid package-hallucination supply-chain risks.

---

## 8. What I Learned

Working on this comparative study during my internship gave me a much clearer, real-world perspective on AI developer tools as a college student:

1. **"Free" and "Student Discount" Are Not the Same Thing:** Early on, I assumed every popular AI tool offered a free student plan. Researching official documentation showed how different they actually are—GitHub Copilot gives verified students unlimited autocomplete for free, OpenAI Codex offers `$100` in credits only in the U.S. and Canada, Cursor ended its open student discount, and Claude Code has no individual `.edu` discount at all.
2. **Autocomplete Tools and Coding Agents Solve Different Problems:** Tools like Cursor Tab and GitHub Copilot shine when you are actively typing inside an editor, while terminal/cloud agents like Claude Code and OpenAI Codex are built for delegating multi-file edits, running tests, and reviewing pull requests.
3. **Privacy Settings Matter Even on Student Projects:** Before reading the privacy policies, I did not realize how differently individual accounts and enterprise accounts are treated, or that leaving training toggles enabled could allow code snippets to be retained for years.
4. **Always Check Official Docs and Dates:** The AI tooling landscape moves quickly. Checking primary company documentation prevented me from recommending retired offerings like Gemini Code Assist's free individual tier (shut down in mid-2026) or Cursor's discontinued global student program.
5. **AI Accelerates Learning Only When You Verify Everything:** The best workflow for a student is using AI to explain concepts, suggest structure, and catch bugs—while still reading every line, running tests locally, and understanding the underlying logic before pushing to GitHub.

---

## 9. Conclusion

Although all five tools use advanced language models to help write software, they fit very different workflows and budgets:

- **GitHub Copilot** is the most balanced starting point for students and multi-IDE developers thanks to free Student Developer Pack access, unlimited completions, and broad editor support.
- **Cursor** delivers the smoothest AI-first editor experience (`Cursor Tab` + `Composer`) and stands out in regions like India with localized `Cursor Start` (`₹649/month`) pricing.
- **Claude Code** is ideal for developers who prefer terminal-driven, deep multi-file reasoning and explicit command-execution approvals, provided they are in a supported region and have a paid Claude plan or API key.
- **OpenAI Codex** excels at asynchronous, parallel agent execution across local CLI/IDE workflows and isolated Codex Cloud containers, especially for eligible U.S./Canada students claiming `$100` in credits.
- **Gemini Code Assist** remains relevant primarily for organizations on existing Google Cloud or Android Studio contracts as Google sunsets standalone subscriptions through 2027 and shifts new development to **Google Antigravity** and **Gemini Enterprise**.

### How to Select the Right Tool

- **If you are a verified student on a `$0` budget:** Start with **GitHub Copilot Student** (unlimited completions across VS Code, JetBrains, and more). If you are in the U.S. or Canada, pair it with **OpenAI Codex**'s `$100` student credit grant.
- **If you want the fastest all-in-one AI editor:** Choose **Cursor** (starting with the Free tier, `Cursor Start` in India, or Plus/Premium).
- **If you work heavily in the terminal on complex multi-file refactors:** Choose **Claude Code** (via Pro/Max/Ultra or API key) or **OpenAI Codex CLI**.
- **If you work on confidential or company repositories:** Verify that you are on a **Business/Enterprise/Commercial API** plan—or have **Privacy Mode / training opt-outs** enabled—before opening private codebases.

---

## 10. Official Documentation

All links below point to official vendor pages verified as of **December 7, 2026**.

### GitHub Copilot
- **Official Website:** [https://github.com/features/copilot](https://github.com/features/copilot)
- **Documentation:** [https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)
- **Pricing:** [https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)
- **Student Eligibility:** [https://education.github.com/pack](https://education.github.com/pack)
- **Privacy Policy:** [https://docs.github.com/en/site-policy/privacy-policies/github-privacy-statement](https://docs.github.com/en/site-policy/privacy-policies/github-privacy-statement)

### Cursor
- **Official Website:** [https://cursor.com](https://cursor.com)
- **Documentation:** [https://docs.cursor.com](https://docs.cursor.com)
- **Pricing:** [https://cursor.com/pricing](https://cursor.com/pricing)
- **Student Program Info:** [https://cursor.com/students](https://cursor.com/students)
- **Privacy Policy:** [https://cursor.com/privacy](https://cursor.com/privacy)

### Claude Code
- **Official Website:** [https://claude.com/product/claude-code](https://claude.com/product/claude-code)
- **Documentation:** [https://code.claude.com/docs](https://code.claude.com/docs)
- **Pricing:** [https://claude.com/pricing](https://claude.com/pricing)
- **Student / Education Info:** [https://anthropic.com/education](https://anthropic.com/education)
- **Privacy Policy:** [https://anthropic.com/legal/privacy](https://anthropic.com/legal/privacy)

### OpenAI Codex
- **Official Website:** [https://chatgpt.com/codex](https://chatgpt.com/codex)
- **Documentation:** [https://developers.openai.com/codex](https://developers.openai.com/codex)
- **Pricing:** [https://openai.com/chatgpt/pricing](https://openai.com/chatgpt/pricing)
- **Student Eligibility (U.S. & Canada):** [https://chatgpt.com/codex/students](https://chatgpt.com/codex/students)
- **Privacy Policy:** [https://openai.com/policies/privacy-policy](https://openai.com/policies/privacy-policy)

### Gemini Code Assist *(and Google Antigravity Transition)*
- **Official Website:** [https://codeassist.google](https://codeassist.google) (Transition Hub: [https://antigravity.google](https://antigravity.google))
- **Documentation:** [https://cloud.google.com/gemini/docs/codeassist/overview](https://cloud.google.com/gemini/docs/codeassist/overview) & [https://developers.google.com/gemini-code-assist](https://developers.google.com/gemini-code-assist)
- **Pricing & Subscription Deprecation Notice:** [https://cloud.google.com/gemini/docs/codeassist/subscriptions](https://cloud.google.com/gemini/docs/codeassist/subscriptions) & [https://cloud.google.com/gemini/docs/deprecations](https://cloud.google.com/gemini/docs/deprecations)
- **Student Info (General Google AI, excludes Code Assist):** [https://gemini.google/students](https://gemini.google/students)
- **Privacy & Security:** [https://cloud.google.com/gemini/docs/codeassist/security-privacy-compliance](https://cloud.google.com/gemini/docs/codeassist/security-privacy-compliance) & [https://cloud.google.com/terms/service-terms](https://cloud.google.com/terms/service-terms)

---

*Prepared for the `ai-assisted-dev-internship` repository. Verification date: December 7, 2026.*

---

## Level 3 – Advanced AI-Assisted Software Development

- [TASK-31: 2026 Industry Check – What Companies Want in AI-Assisted Software Development](./TASK-31-Industry-Check-2026/README.md)
- [TASK-32: Pharmacy Expiry Management System](./TASK-32-Pharmacy-Expiry-Management/README.md)
- [TASK-33: School Fee Collection Portal](./TASK-33-School-Fee-Collection/README.md)
- [TASK-34: College Placement Management Portal](./TASK-34-College-Placement-Portal/README.md)
- [TASK-35: Manufacturing Warranty Claim Management](./TASK-35-Manufacturing-Warranty-Management/README.md)
