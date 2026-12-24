# AWS Free Tier Account Setup & Security Guide for BS CADO Students

**Prepared for:** BS CADO (Cloud Application Development and Operations) Students  
**Workshop Context:** `cado-cloud-workshop-main`  
**Author:** Iqbal uddin Khan  

> **Cost & Security Reminder:** Never use the AWS Root user for daily lab work. Enable Multi-Factor Authentication (MFA) and AWS Budgets/billing alerts before launching EC2 instances or monitoring stacks.

---

## Table of Contents

1. [Overview & Context for BS CADO](#1-overview--context-for-bs-cado)
2. [Core Concepts: Root User, IAM Users, and the AWS Console](#2-core-concepts-root-user-iam-users-and-the-aws-console)
3. [Pre-Setup Checklist & Important Billing Realities](#3-pre-setup-checklist--important-billing-realities)
4. [Step-by-Step: Creating an AWS Free Tier Account](#4-step-by-step-creating-an-aws-free-tier-account)
5. [Post-Signup Security & Cost Guardrails (Mandatory)](#5-post-signup-security--cost-guardrails-mandatory)
6. [Connecting Your Account to `cado-cloud-workshop-main`](#6-connecting-your-account-to-cado-cloud-workshop-main)
7. [End-of-Lab Cleanup Checklist](#7-end-of-lab-cleanup-checklist)
8. [Troubleshooting & Student FAQs](#8-troubleshooting--student-faqs)

---

## 1. Overview & Context for BS CADO

In the **BS CADO Cloud Workshop** (`cado-cloud-workshop-main`), you will practice deploying cloud infrastructure, running containerized services (via Docker Compose, Nginx, Prometheus, and Grafana), testing storage/API workflows, and inspecting virtual machines.

To complete these labs safely without surprise charges, you need:
- An **AWS Free Tier** account (for eligible services and limits).
- A clear mental model of **identity** (Root vs. IAM) and **interfaces** (Console vs. CLI/SSH).
- **Billing alerts and budgets** configured before launching any EC2 instances or storage resources.

> **Archive Note:** This guide aligns with the repository layout in `cado-cloud-workshop-main.zip`. For hands-on commands and lab procedures, pair this document with [docs/LAB_GUIDE.md](LAB_GUIDE.md) and the workshop root [README.md](../README.md).

---

## 2. Core Concepts: Root User, IAM Users, and the AWS Console

### What is the AWS Root User?

The **Root User** is the single identity created when you first register an AWS account using your email address and password.

- **Capabilities:** Unrestricted access to **all** AWS services and resources in the account, including billing, account closure, and IAM policies.
- **Analogy for CADO Students:** Think of the Root User as the **Managing Partner / Owner Master Key** to the firm's vault.
- **Rule of Thumb:** Use it to create the account, enable MFA, set up billing alerts, and create an **IAM Administrator/Student user**—then **lock it away** for daily lab work.

### What is IAM (Identity and Access Management)?

**IAM** lets you create non-root identities (**IAM Users** or **IAM Roles**) with scoped permissions.

- **Why use it:** Limits blast radius if a credential is leaked or a script misbehaves.
- **Best practice:** Enable MFA on both the Root user and your IAM user.

### What is the AWS Management Console?

The **AWS Management Console** is the web-based graphical user interface (GUI) for AWS (`https://console.aws.amazon.com/`).

- **What you do there:**
  - Select your **AWS Region** (top-right corner—critical because EC2 instances, billing views, and quotas can be region-specific or global).
  - Launch and inspect EC2 instances (relevant to `scripts/aws-user-data.sh` and `scripts/aws-webserver.sh`).
  - Monitor **Billing and Cost Management** and **AWS Budgets**.
  - Manage IAM users, roles, and MFA devices.
- **Console vs. CLI/SSH:** The Console is great for visual setup and verification; day-to-day lab commands (Docker, inspection scripts, load generation) typically happen over SSH/CLI.

---

## 3. Pre-Setup Checklist & Important Billing Realities

Before clicking **Create an AWS Account**:

1. **Email Address:** A personal or academic email you can access long-term (avoid an address that expires right after graduation if you need account recovery).
2. **Phone Number:** Capable of receiving SMS or voice verification codes.
3. **Payment Method:** A valid debit/credit card supporting international/online transactions and temporary verification authorizations (often a small refundable hold).
4. **Understand "Free Tier" Nuances:**
   - AWS Free Tier has **three buckets**: Always Free, 12-Months Free (for eligible accounts/offers), and Short-Term Trials.
   - **Data transfer, public IPv4 charges, EBS volume sizes, and non-default instance types** can still incur charges even during labs.
   - **Region discipline:** Pick one workshop region and stick to it so you don't forget running resources in another region.

---

## 4. Step-by-Step: Creating an AWS Free Tier Account

### Step 1: Start Registration
1. Go to `https://aws.amazon.com/` and click **Create an AWS Account** (or **Sign in to the Console** -> **Create a new AWS account**).
2. Enter your **Root user email address** and an **AWS account name** (e.g., `bs-cado-iqbal-lab`).
3. Click **Verify email address**, retrieve the verification code from your inbox, and verify.

### Step 2: Set the Root Password
1. Create a strong, unique password (store it in a password manager).
2. Confirm the password and continue.

### Step 3: Contact Information
1. Choose **Personal** (unless your institution explicitly instructs an Organization/Business setup).
2. Enter your full name, phone number, country/region, address, and postal code.
3. Accept the AWS Customer Agreement and continue.

### Step 4: Billing Information
1. Enter your card details and billing address.
2. Complete any 3D Secure / bank OTP verification prompt.
3. Wait for payment verification to succeed.

### Step 5: Identity Verification
1. Choose SMS or voice call verification.
2. Enter your phone number and complete the CAPTCHA.
3. Enter the verification code sent to your phone.

### Step 6: Select Support Plan
1. Select **Basic support - Free** (sufficient for BS CADO student labs).
2. Click **Complete sign up**.

### Step 7: First Sign-In
1. Open the AWS Management Console.
2. Sign in as **Root user** using your email and password.
3. Confirm the account is active (propagation can occasionally take a few minutes).

---

## 5. Post-Signup Security & Cost Guardrails (Mandatory)

Complete these steps **before** running any workshop scripts:

1. **Enable MFA on the Root User:**
   - Go to **IAM** -> **Root user** / **MFA** (or **Account settings** -> **Security credentials**).
   - Register an authenticator app (or passkey/hardware MFA).
2. **Create an IAM User for Daily Lab Work:**
   - In **IAM** -> **Users** -> **Create user** (e.g., `cado-student`).
   - Enable Console access if needed, attach only the permissions required for your coursework, and enable MFA on this user too.
3. **Enable Billing Alerts & Budgets:**
   - Open **Billing and Cost Management** -> **Billing preferences** (enable Free Tier alerts / invoice alerts if available in your console view).
   - Create an **AWS Budget** (e.g., `$1` or `$5` threshold) with email notifications so you get early warnings.
4. **Lock Down Account Alias & Region:**
   - Set a clear region in the top-right dropdown.
   - Bookmark the **Billing** and **EC2** consoles.

---

## 6. Connecting Your Account to `cado-cloud-workshop-main`

Once your account and guardrails are ready:

1. Review the workshop documentation in your repository (`README.md`, `REPORT.md`, `docs/LAB_GUIDE.md`, and `slides/BS CADO Cloud Lab Deck V5.pdf`).
2. Inspect the provisioning and deployment scripts before executing:
   - `scripts/aws-user-data.sh`
   - `scripts/aws-webserver.sh`
   - `scripts/deploy.sh`
   - `scripts/inspect-vm.sh`
   - `scripts/containers.sh`
3. Verify your security group / firewall rules (only open required ports; avoid `0.0.0.0/0` for SSH unless intentionally scoped for a short lab).
4. Bring up application/monitoring components as instructed by the lab guide (`docker-compose.yml`, `api/`, `nginx/`, `prometheus/`, `grafana/`).

---

## 7. End-of-Lab Cleanup Checklist

To avoid ongoing charges after class or practice sessions:

- [ ] Terminate EC2 instances (stopping an instance still keeps EBS storage billing).
- [ ] Delete unused EBS volumes, Elastic IPs, and snapshots.
- [ ] Remove test S3 buckets/objects created during storage demos (`tools/storage_demo.py`).
- [ ] Check **Billing & Cost Management** the next day to confirm usage returned to baseline.

---

## 8. Troubleshooting & Student FAQs

- **Card declined during sign-up:** Confirm international/online payments and card-not-present limits are enabled with your bank; retry after checking for duplicate pending authorizations.
- **Verification SMS never arrives:** Try voice call verification or check network/carrier blocking.
- **Can't see my EC2 instance:** Check the **Region** selector in the top-right corner of the AWS Console.
- **Should I share my Root credentials with a teammate?** No. Never share Root credentials; use separate accounts or scoped IAM access per instructor guidelines.
