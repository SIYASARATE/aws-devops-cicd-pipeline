# Module 06: AWS DevOps & CI/CD — Learning Notes
**Intern:** Siya Sarate | **Program:** Codemax Cloud & DevOps Internship

## 1. Git & GitHub Fundamentals
- **Git:** A distributed version control system (VCS) installed locally that tracks file changes through snapshots called **commits**.
- **GitHub:** A cloud hosting platform for Git repositories enabling remote backups, collaboration, Pull Requests (PRs), code reviews, and automation.
- **Core Workflow:** `git status` → `git add .` → `git commit -m "message"` → `git push origin main`

## 2. Understanding Version Control
- Keeps a complete history of every change (who changed what, when, and why).
- Supports **branching** (e.g., `main` for stable code, feature branches for new work) so teams can work safely without breaking live builds.
- Allows rolling back to a previous working commit if a deployment introduces a bug.

## 3. Continuous Integration (CI) & Continuous Deployment (CD)
- **Continuous Integration (CI):** Automatically checks, builds, and tests code every time someone pushes a commit or opens a Pull Request—catching errors early.
- **Continuous Delivery:** Keeps validated builds packaged and ready to release to staging/production with one click/approval.
- **Continuous Deployment (CD):** Automatically deploys every passing build to the live environment without manual file uploads.

## 4. AWS CI/CD Concepts
| Stage | Purpose | AWS / Ecosystem Service |
| :--- | :--- | :--- |
| **Source** | Store & version source code | GitHub / Git repository |
| **Build & Test** | Compile, lint, run automated tests & package artifacts | **AWS CodeBuild** (or GitHub Actions) |
| **Deploy** | Roll out updates to EC2, ECS, Lambda, or S3 | **AWS CodeDeploy** / `aws s3 sync` |
| **Orchestration** | Connect all stages into one automated workflow | **AWS CodePipeline** |

## 5. Deployment Pipeline Workflow (Implemented in This Repo)
This repository runs an automated **GitHub Actions** pipeline (`.github/workflows/ci-cd.yml`) on every push to `main`:
1. **Checkout Source Code:** Pulls the latest commit from GitHub.
2. **Verify Required Files:** Ensures `index.html`, `app.py`, `README.md`, and `LEARNING_NOTES.md` exist and are non-empty.
3. **CI Syntax & HTML Checks:** Runs `python3 -m py_compile app.py` and validates required HTML tags (`<!DOCTYPE html>`, `<title>`).
4. **Package Build Artifact:** Uploads `index.html` as a `static-site-build` artifact.
5. **Deploy Stage Verification:** Downloads the packaged artifact and writes a deployment summary to the GitHub Actions run page.

> **Production AWS Extension:** Replacing the final step with AWS OIDC/IAM credentials and `aws s3 sync . s3://<bucket-name>` automatically pushes every passing commit directly to Amazon S3.
