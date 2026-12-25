# Enterprise IAM Platform: Automated Employee Access From Hire To Offboarding

**Michael Williams** · Identity And Access Management (IAM) · Privileged Access (PAM) · **Open to remote roles**<br>
**Certified:** SC-300 · Security+ · Network+ · AWS Machine Learning Engineer<br>
[LinkedIn](https://www.linkedin.com/in/michael-williams-21938325a) · [michaelladorian@outlook.com](mailto:michaelladorian@outlook.com)

[![She quit. Still has access? Watch the lab.](docs/player.jpg)](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/)

<a href="https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/oidc/"><img src="docs/buttons/oidc.png" alt="OIDC" height="40"></a>
<a href="https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/jml/"><img src="docs/buttons/jml.png" alt="Joiner, Mover, Leaver" height="40"></a>
<a href="https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/pim/"><img src="docs/buttons/pim.png" alt="PIM" height="40"></a>
<a href="https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/break-glass/"><img src="docs/buttons/break-glass.png" alt="Break-Glass" height="40"></a>
<a href="https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/access-reviews/"><img src="docs/buttons/access-reviews.png" alt="Access Reviews" height="40"></a>

## The Lab

I'm Michael. This is a hybrid identity platform I designed for a simulated hospital. The core is **Active Directory** on-site, synced to **Microsoft Entra ID** in the cloud. Everything else connects to that.

Each video takes one ticket: what broke, how I fixed it, and the proof it worked.

- **A leaver's access, shut off:** Active Directory in 7 seconds, Entra ID in under 3 minutes, AWS in 9 minutes.
- **Users covered by an enforced MFA policy:** from 0% to 100%.

## What You'll See

**[Joiner, Mover, Leaver](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/jml/)**<br>
New hire, Day one access, Access requests, Job change, Leaver<br>
*Entra ID, Active Directory, ServiceNow, AWS, PowerShell*

**[Single Sign-On: OIDC, OAuth 2.0 And SAML](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/sso/)**<br>
OIDC and PKCE, App roles and group claims, OAuth 2.0 API access, Secrets and certificates, Consent phishing, SAML and SCIM, Okta to Entra migration<br>
*Entra ID, Okta, AWS, Grafana, Docker*

**[MFA And Conditional Access](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/mfa/)**<br>
Conditional Access and passkeys, Account recovery, Intune device compliance<br>
*Entra ID, Intune*

**[Privileged Access: PIM And PAM](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/pam/)**<br>
PIM, Break-glass accounts, Delinea and HashiCorp Vault, AWS and Azure admin access, Active Directory tiering<br>
*Entra PIM, Delinea Secret Server, HashiCorp Vault, Active Directory, AWS, Azure*

**[Access Governance](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/governance/)**<br>
Access packages, Access reviews and separation of duties, Guest access, Service accounts and AI agents, Audit evidence<br>
*Entra ID Governance, ServiceNow*

**[Detection And Response](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/detection/)**<br>
Risky sign-ins in Sentinel and Splunk, Stolen account containment<br>
*Microsoft Sentinel, Splunk, Entra ID*

**[Access As Code: Terraform And GitHub](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/watch/access-as-code/)**<br>
Terraform and pull requests, Configuration drift<br>
*Terraform, GitHub Actions*

Every completed ticket is on the [All Tickets page](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/tickets/).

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

[![23 tickets closed on 8 days](docs/activity.svg)](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/#activity)

## How I Built It

I made the design decisions and built it with an AI coding assistant.
