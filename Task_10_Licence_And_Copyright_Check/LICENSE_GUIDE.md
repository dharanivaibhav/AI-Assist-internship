# Beginner's Guide to Software Licences, Copyright, and AI-Generated Code

> **Disclaimer:** This guide is an educational summary for software developers, not formal legal advice. When making commercial or organizational compliance decisions, consult your organization's legal or open-source compliance team.

---

## 1. What Software Licensing Means
A **software licence** is a legally binding document attached to a software project that defines **what others are allowed to do** with the code—and under what conditions.

Common permissions and conditions covered by a licence include:
- Can you **use** the code in personal, academic, or commercial projects?
- Can you **modify** the code?
- Can you **redistribute** the original or modified code?
- Must you include **copyright notices** or licence text?
- Must derivative works share the same licence (**copyleft**)?
- Does the author provide any **warranty** or accept **liability**?

---

## 2. Why Licences Are Important in Software Development
1. **Default Copyright Protection:** Under general copyright principles (in most jurisdictions), original code is automatically protected by copyright the moment it is written—even if there is no `©` symbol or `LICENSE` file. **Publicly visible does not mean free to copy.** Without a licence, others generally have no legal permission to copy, modify, or redistribute the code.
2. **Clarity for Collaboration:** A clear `LICENSE` file tells teammates, employers, and open-source contributors exactly how they can safely use your repository.
3. **Preventing Compliance Conflicts:** Mixing incompatible licences (for example, incorporating strong-copyleft code into a closed-source proprietary product without complying with distribution rules) can force a project to be pulled, rewritten, or re-licensed.
4. **Limiting Author Liability:** Almost all standard open-source licences include a disclaimer stating the software is provided "AS IS" without warranty.

---

## 3. Copyright vs. Licence-Specific Obligations
It is important to separate **general copyright principles** from **obligations created by a specific licence**:

| Concept | General Copyright Principles | Licence-Specific Obligations |
| --- | --- | --- |
| **How it arises** | Automatic when original creative expression (code) is fixed in a tangible/digital form. | Granted explicitly by the copyright holder through a chosen licence (e.g., MIT, Apache 2.0, GPL). |
| **Who owns it** | Typically the author—or the employer/client under work-for-hire / employment contracts. | Ownership stays with the copyright holder; the licence grants *permissions* to users. |
| **What isn't copyrighted** | Pure ideas, abstract algorithms, mathematical formulas, or trivial/unoriginal syntax (exact boundaries vary by jurisdiction). | A licence may still attach specific conditions to redistributing the licensed implementation (such as preserving notices, documenting changes, or sharing source code). |

---

## 4. Common Open-Source Licences Explained

### 4.1 MIT Licence
- **Category:** Permissive.
- **How it works:** Very short and simple. Anyone can use, copy, modify, merge, publish, distribute, sublicense, and sell copies of the software—including in closed-source commercial software.
- **Key obligation:** You must preserve the original copyright notice and the MIT licence permission notice in all copies or substantial portions of the software.
- **Warranty:** Provided "AS IS", without warranty or liability.

### 4.2 Apache 2.0 Licence
- **Category:** Permissive (with explicit patent grant).
- **How it works:** Allows free use, modification, and distribution in both open-source and proprietary projects.
- **Key obligations:**
  - Preserve copyright, patent, trademark, and attribution notices (including any `NOTICE` file, if present).
  - State significant changes made to modified files.
- **Special feature:** Includes an explicit **patent grant** from contributors to users, plus a **patent retaliation clause** (the patent licence terminates if you sue someone claiming the software infringes a patent).

### 4.3 GNU GPL (General Public License — e.g., GPLv2, GPLv3)
- **Category:** Strong Copyleft.
- **How it works:** Designed to keep software free and open-source for all downstream users. You can run, study, modify, and distribute the software.
- **Key obligations:**
  - If you distribute copies or modified/derivative versions, you **must license the entire distributed work under the same GPL terms** and make the **complete corresponding source code** available to recipients.
  - Preserve copyright notices and clearly mark modified files with change dates.
  - GPLv3 additionally includes explicit patent grants and protections against hardware restrictions ("tivoization").

### 4.4 BSD Licence (2-Clause and 3-Clause)
- **Category:** Permissive.
- **How it works:** Very similar to MIT in allowing reuse in both open-source and proprietary projects.
- **Variants:**
  - **BSD 2-Clause ("Simplified BSD"):** Requires retaining the copyright notice, list of conditions, and disclaimer in source and binary distributions.
  - **BSD 3-Clause ("New" or "Revised" BSD):** Adds a third clause prohibiting use of the copyright holder's or contributors' names to endorse or promote derived products without prior written permission.

---

## 5. Licence Comparison Table

| Licence | Type | Commercial Use Allowed? | Proprietary / Closed-Source Derivatives Allowed? | Must Disclose Source Code on Distribution? | Attribution / Notice Required? | Explicit Patent Grant? |
| --- | --- | --- | --- | --- | --- | --- |
| **MIT** | Permissive | Yes | Yes | No | Yes (copyright + licence text) | No |
| **BSD 2-Clause / 3-Clause** | Permissive | Yes | Yes | No | Yes (copyright + conditions + disclaimer; 3-Clause also restricts endorsement) | No |
| **Apache 2.0** | Permissive | Yes | Yes | No | Yes (licence, `NOTICE` file if present, and mark modified files) | Yes |
| **GNU GPL (v2 / v3)** | Strong Copyleft | Yes | **No** (distributed derivatives must be GPL) | **Yes** (must provide source under GPL) | Yes (copyright, licence text, change notices) | GPLv3: Yes / GPLv2: Implicit at best |

---

## 6. Code Ownership and Attribution

### Code Ownership
- When you write original code for a personal project, you generally own the copyright.
- When you write code as part of a job or paid internship, employment or internship agreements often assign ownership ("work made for hire") to the company.
- Copying someone else's code does **not** make you the owner; you remain bound by the original author's copyright and licence terms.

### Attribution and When It Is Required
**Attribution** means crediting the original author and preserving their copyright and licence notices.
- **Required when:** You copy, adapt, or redistribute third-party code governed by licences such as MIT, BSD, Apache 2.0, or GPL.
- **How to provide it properly:** Keep the original copyright header in reused files, include a copy of the third-party licence text (for example in `LICENSE` or `THIRD_PARTY_NOTICES.md`), and preserve any `NOTICE` file (for Apache 2.0) or state modifications clearly where required.

---

## 7. AI Coding Tools & Public-Code Resemblance
AI coding assistants are trained on large datasets of source code and text. Because common idioms, boilerplate, or memorized snippets appear in training data, an AI assistant can occasionally output code that closely resembles or matches publicly available code from open-source repositories.

### GitHub Copilot's Public-Code Matching and Code Referencing Settings
According to GitHub's official Copilot documentation:
- GitHub Copilot includes a setting called **"Suggestions matching public code"** with two options:
  - **Block:** Copilot compares code suggestions (together with roughly 150 characters of surrounding context) against an index of public code on GitHub.com. If a match or close match is found, the suggestion is suppressed and not shown. *(Note: some surfaces such as certain chat, CLI, or experimental models may handle or log matches differently.)*
  - **Allow:** Copilot permits suggestions that match public code and surfaces **code references**—links to matching public repositories on GitHub.com along with their detected licence information (such as MIT or GPL-3.0) so developers can review them.
- For **Organization or Enterprise** Copilot plans, administrators can centrally enforce this policy so individual members cannot override it.

### Do All AI Tools Have Identical Settings?
**No.** Different AI coding assistants (and different model providers or IDE extensions) have different training pipelines, filters, and policy controls. Some tools do not provide built-in public-code matching filters or source-licence citations at all. Therefore, **never assume** that an unflagged AI suggestion is automatically licence-free or safe to paste without review.

---

## 8. Why Developers Should Review Generated Code Before Using It
1. **Security & Correctness:** AI can suggest insecure patterns (SQL injection, hardcoded secrets, deprecated APIs) or subtle logic bugs.
2. **Licence & Copyright Hygiene:** If a non-trivial block of generated code matches a copyleft or restricted repository, pasting it unreviewed could introduce unfulfilled licence obligations.
3. **Project Consistency:** AI may invent dependencies, styles, or architectural patterns that conflict with your project's actual codebase.
4. **Accountability:** The developer who commits the code—not the AI tool—is responsible for its quality, security, and licence compliance.

---

## 9. When AI-Generated Code Should NOT Be Used
Do **not** accept or commit AI-generated code in these situations:
1. **Unknown or Incompatible Licence:** A code-reference check shows the snippet comes from a project with no licence ("all rights reserved") or a licence incompatible with your project (e.g., GPLv3 code inside a proprietary closed-source app).
2. **Missing Required Attribution:** You know or discover the code is reused from a licensed third-party project, and you cannot or have not included the required copyright/licence/NOTICE attribution.
3. **Copyright Violations:** You deliberately prompt an AI tool to reproduce a copyrighted library, commercial product, or specific author's code verbatim to bypass its licence.
4. **Confidential or Proprietary Code:** Never paste company secrets, private customer data, API keys, or proprietary source code into unapproved public AI tools—and never commit proprietary snippets leaked or copied from unauthorized sources.
5. **Unverified Code Copied from Unknown Sources:** Large, complex, or suspiciously specific implementations (such as cryptography, parsers, or licensing checks) whose origin, correctness, and safety you have not verified.

---

## 10. Practical Examples of Responsible AI-Assisted Coding

### Example A: Using AI for Standard Boilerplate vs. Large Copied Logic
- **Responsible:** Asking AI to draft a small, standard Python `unittest` skeleton or input-validation helper, then reviewing every line, simplifying it, and running tests to verify it fits your project.
- **Irresponsible:** Accepting a 200-line custom algorithm verbatim when a code-reference warning flags a matching GPL-licensed repository, without checking compatibility or attribution.

### Example B: Handling a Matched Public-Code Reference
- Suppose GitHub Copilot (with matching set to **Allow**) flags a suggestion with a **code reference** to an **MIT-licensed** repository.
- **Responsible action:** Decide whether you actually need that snippet. If you use a substantial portion of it, check the source repository's `LICENSE` file and record the required copyright notice and MIT attribution in your project's notices—or write your own clean implementation from scratch.

### Example C: Protecting Sensitive Data in Prompts
- **Responsible:** Replace real credentials, personal emails, or internal URLs with safe placeholders (`example_user`, `127.0.0.1`, `SAMPLE_TOKEN`) before prompting an AI tool.
- **Irresponsible:** Pasting `.env` files, database passwords, or private internship/client data into an AI chat prompt.
