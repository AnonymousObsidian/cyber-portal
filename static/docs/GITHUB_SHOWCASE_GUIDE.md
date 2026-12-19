# How to Showcase Your Projects on GitHub

GitHub is where many security employers look first. A well-kept profile shows that you can organise work, document
it, and keep it safe. This guide walks you through setting up your account, one repository per project, and a profile
that people will trust.

## 1. Set up your account safely

1. Create an account with a professional username (for example `firstname-lastname`). It becomes your public address.
2. Turn on **two-factor authentication** (Settings > Password and authentication). Use an authenticator app or a passkey.
3. Add an SSH key so you can push code without typing passwords (Settings > SSH and GPG keys).
4. Fill in your profile: name, a short bio that states your target role, your location, and a link to your portfolio site.
5. Use a profile README: create a repository with the same name as your username and add a short introduction, your
   focus areas, your projects and your certificate links.

## 2. One repository per project

Each portfolio project gets its own repository. Use this structure:

```text
project-name/
  README.md          the write-up (see section 3)
  LICENSE            a licence (MIT is a common choice for sample code)
  .gitignore         keeps secrets, keys, virtual environments and large captures out of Git
  docs/              reports, diagrams and screenshots
  src/               scripts or configuration files
  samples/           sanitised sample logs, scans or data (never real data)
  tests/             tests for your scripts, if you wrote any
```

Name repositories clearly: `log-triage-python`, `multi-lan-network-build`, `pentest-report-lab`. Avoid names like
`project1`.

## 3. A README that sells the project

Use this template for every project README:

```markdown
# Project title

One sentence: what this project does and why it matters.

## Summary
Two or three sentences with the result, in plain numbers where possible.

## Scope and environment
What was in scope, the lab or dataset used, and the tools.

## Approach
Numbered steps, with commands or configuration excerpts.

## Evidence
Screenshots or output, each with a one-line caption.

## Results
What worked, what you measured, and what you would change.

## Run it yourself
Exact steps to reproduce the project, including prerequisites.

## Ethics and safety
Confirm that the work was done in an authorised lab, and that all data is sanitised.

## Author
Your name, role target and a link to your portfolio.
```

## 4. Make the repository safe to publish

- **Add a `.gitignore` before the first commit.** Include `.env`, `*.pem`, `*.key`, `__pycache__/`, `venv/`, `*.pcap` and any folder with real captures.
- **Never commit secrets.** Read keys from environment variables. Use placeholder values in examples, for example `API_KEY=your-key-here`.
- **Turn on secret scanning and push protection** (Settings > Code security). GitHub stops many accidental leaks before they reach the public repository.
- **Turn on Dependabot alerts** so you hear about vulnerable dependencies in your own code.
- **Use sanitised samples.** Replace real addresses with documentation ranges (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24).
- **Write a SECURITY.md** saying how to report a vulnerability in your project, even a sample project.

## 5. Commit like a professional

- Commit small, related changes with clear messages: `Add failed-login parser for SSH logs`, not `update`.
- Use a branch and a pull request for each feature, even when you work alone. The pull request description becomes a
  record of your reasoning.
- Write the reason in the commit message when the change is not obvious.
- Tag releases (for example `v1.0`) when a project is finished, so reviewers know which version to read.

## 6. Add GitHub Actions to show automation

Add a workflow to each project that runs a linter or tests on every push. This shows that you automate quality checks.
A simple example for a Python project:

```yaml
name: checks
on: [push, pull_request]
permissions:
  contents: read
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install ruff && ruff check .
```

Notice `permissions: contents: read`. Least-privilege workflow tokens are a security habit reviewers look for.
Pin third-party actions to a full commit SHA once you are comfortable with the pattern.

## 7. Pin and present your best work

- Pin up to six repositories to your profile (Customise your pins). Pin your strongest, most complete projects.
- Each pinned repository should have a clear description, a topic list (for example `security`, `python`, `wazuh`),
  and a website link to the write-up page.
- Use GitHub Pages to publish a one-page portfolio from a repository. Link each project and your certificates.

## 8. Mistakes that cost employers' trust

- Committed credentials, even if later deleted (rotate them immediately, then clean the history).
- Real customer data, screenshots with personal information, or live IP addresses.
- Projects with no README, or READMEs that only say "this is my project".
- Copied code with no attribution or explanation of what you changed.
- Testing systems you do not own or are not authorised to test. Say clearly that work was in a lab.

## 9. A short checklist

- [ ] Two-factor authentication on, SSH key added, professional profile
- [ ] Profile README written, with your target role and portfolio link
- [ ] One repository per project, named clearly
- [ ] Each README follows the template, with evidence and an ethics note
- [ ] `.gitignore` present, secret scanning and push protection on
- [ ] Sanitised samples only; no real data or credentials in history
- [ ] A workflow runs on every push
- [ ] Best six repositories pinned, with topics and descriptions
- [ ] Portfolio site links to every project and your certificates
