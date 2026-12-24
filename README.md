# Enterprise IAM Platform: Automated Employee Access From Hire To Offboarding

[![She quit. Still has access? Watch the videos.](player.jpg)](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/)

A working identity lab for a made-up hospital, built on **Microsoft Entra ID**, Active Directory, AWS, Okta, ServiceNow and **Terraform**. Each video follows one job from start to finish.

**[Watch the videos](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/)**

## What You'll See

- **Joiner, Mover, Leaver.** What happens to someone's access when they're hired, change jobs or leave.
- **Single Sign-On: OIDC, OAuth 2.0 And SAML.** One work sign-in for every app, and what to check when it breaks.
- **MFA And Conditional Access.** The rules that decide who can sign in, from where, and with what.
- **Privileged Access: PIM And PAM.** Admin rights only when they're needed, with a record of who used them.
- **Access Governance.** Checking that people should still have what they have, and proving it.
- **Detection And Response.** Catching a bad sign-in, and shutting it down.
- **Access As Code: Terraform And GitHub.** Changing access through a reviewed code change, not a click.

## Ticket Activity

23 tickets closed on 8 days. [See which ones](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/#activity)

[![23 tickets closed on 8 days](activity.svg)](https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/#activity)

## The Code

- [Access packages in Terraform](chapters/1-joiner-mover-leaver/access-packages)
- [Grafana sign-in with OIDC](chapters/2-single-sign-on/grafana-oidc)
- [GitHub to AWS with no stored key](chapters/2-single-sign-on/aws-oidc)
- [An API that checks its tokens](chapters/2-single-sign-on/protected-api)
- [The clinic's Okta apps in Terraform](chapters/2-single-sign-on/okta-apps)
- [PIM roles and rules in Terraform](chapters/4-privileged-access/pim)
- [Audit evidence store in Terraform](chapters/5-access-governance/evidence-store)

## Where It Stands

The first videos have no voice. I'm refilming them and talking through the work, so some chapters are still coming. I built the lab with an AI coding assistant, and I made the design decisions.
