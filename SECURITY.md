# Security Policy

## Supported Versions

This project is a hands-on tutorial. Only the latest version of the `master` branch
is actively supported. Older tags and historical snapshots do not receive security
updates.

| Version            | Supported          |
| ------------------ | ------------------ |
| `master` (latest)  | :white_check_mark: |
| Older tags / forks | :x:                |

## Reporting a Vulnerability

Please **do not** open a public GitHub Issue for security vulnerabilities.

We use **GitHub Private Vulnerability Reporting** so that issues can be discussed
and patched before public disclosure.

### How to report

1. Navigate to the repository on GitHub:
   <https://github.com/HiromuSato-com/k8s-by-helm>
2. Click the **Security** tab.
3. Click **Report a vulnerability** (under "Private vulnerability reporting").
4. Fill in the form with:
   - A clear description of the issue
   - Steps to reproduce
   - Affected components (e.g. Terraform module, Helm chart, application code)
   - Suggested fix (optional)

Reference: [Privately reporting a security vulnerability — GitHub Docs](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability)

### What to expect

- **Acknowledgement**: We aim to acknowledge new reports within **7 days**.
- **Triage**: We will assess severity and ask for further information if needed.
- **Resolution**: For valid issues, we will work on a fix and coordinate a
  disclosure timeline with you.
- **Credit**: With your permission, we will credit you in the security advisory.

### Scope

In scope:

- Misconfigurations in this repository's Terraform / Helm / Kubernetes manifests
  that could lead to credential exposure, privilege escalation, or unauthorized
  access when followed as written.
- Vulnerabilities in the sample application code (`app/backend`, `app/frontend`).
- Insecure defaults in CI workflows (`.github/workflows/`).

Out of scope:

- Vulnerabilities in upstream dependencies (please report those to the upstream
  project). We will, however, fix our pinned versions where applicable.
- Issues in your own AWS account configuration that are not caused by this
  repository's instructions.
- Hypothetical risks without a concrete reproduction path.

## Thank You

Security reports help everyone using this tutorial stay safe. Thank you for
taking the time to disclose responsibly.
