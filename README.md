# Enterprise IAM Platform: Automated Employee Access From Hire To Offboarding

[![She quit. Still has access? Watch the lab.](player.jpg)](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/)

**[▶ Watch the lab](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/)**

**Michael Williams** · Identity And Access Management (IAM) · Privileged Access (PAM) · **Open to remote roles**

**Certified:** SC-300 · Security+ · Network+ · AWS Machine Learning Engineer

[LinkedIn](https://www.linkedin.com/in/michael-williams-21938325a) · [michaelladorian@outlook.com](mailto:michaelladorian@outlook.com)

## The Lab

I'm Michael. This is a hybrid identity platform I designed for a simulated hospital. The core is **Active Directory** on-site, synced to **Microsoft Entra ID** in the cloud. Everything else connects to that.

It's a video series. Each video takes one ticket: what broke, how I fixed it, and the proof it worked.

## Results From The Lab

- **A leaver's access, shut off:** Active Directory in 7 seconds, Entra ID in under 3 minutes, AWS in 9 minutes.
- **Users covered by an enforced MFA policy:** from 0% to 100%.

## What You'll See

- **Joiner, Mover, Leaver:** accounts, apps and sign-outs that follow one HR record. *Entra ID, Active Directory, ServiceNow, AWS, PowerShell*
- **Single Sign-On: OIDC, OAuth 2.0 And SAML:** one work account for every app: OIDC with PKCE, OAuth 2.0 tokens, SAML, SCIM, and moving an app from Okta. *Entra ID, Okta, AWS, Grafana, Docker*
- **MFA And Conditional Access:** Conditional Access policies, passkeys, account recovery and device health. *Entra ID, Intune*
- **Privileged Access: PIM And PAM:** admin rights that expire, break-glass accounts, and vaulted admin passwords. *Entra PIM, Delinea Secret Server, HashiCorp Vault, Active Directory, AWS, Azure*
- **Access Governance:** access packages, access reviews, separation of duties, guests, service accounts and audit evidence. *Entra ID Governance, ServiceNow*
- **Detection And Response:** investigating a risky sign-in and shutting down a stolen account. *Microsoft Sentinel, Splunk, Entra ID*
- **Access As Code: Terraform And GitHub:** access changed through a pull request, and a nightly check for changes made by hand. *Terraform, GitHub Actions*

## The Code

- [Access packages in Terraform](chapters/1-joiner-mover-leaver/access-packages)
- [Grafana sign-in with OIDC](chapters/2-single-sign-on/grafana-oidc)
- [GitHub to AWS with no stored key](chapters/2-single-sign-on/aws-oidc)
- [An API that checks its tokens](chapters/2-single-sign-on/protected-api)
- [The clinic's Okta apps in Terraform](chapters/2-single-sign-on/okta-apps)
- [PIM roles and rules in Terraform](chapters/4-privileged-access/pim)
- [Audit evidence store in Terraform](chapters/5-access-governance/evidence-store)

## Ticket Activity

23 tickets closed on 8 days. [See which ones](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/#activity)

[![23 tickets closed on 8 days](activity.svg)](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/#activity)

## How I Built It

I made the design decisions and built it with an AI coding assistant.
