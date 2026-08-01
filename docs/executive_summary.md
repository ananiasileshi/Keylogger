# Executive Summary (Non-Technical)

**For stakeholders, examiners, and anyone who isn't a security engineer.**

## The problem in plain English
A **keylogger** is a small program that secretly records everything a person types —
usernames, passwords, credit-card numbers. They are one of the most common ways real
cybercriminals steal credentials. Many of them are specifically designed to **hide from
antivirus software**, which makes them dangerous.

## What this project did
We built keyloggers in a **controlled, ethical lab on our own machine**, then built
several different ways to **catch them** — and, most importantly, we **measured how well
each detection method works** and where the gaps are.

Think of it like a test lab: we create the "attacker," try to defend against it, and
write down exactly what works and what doesn't.

## What we found (the headline result)
- **Looking at a file's "fingerprint" (signature detection)** — the classic approach used
  by antivirus — caught only **about half** of the variants. When a keylogger hides or
  encrypts its code, this method misses it.
- **Watching what a program *does* while it runs (behavioral detection)** and **examining
  its memory** caught the evasive variants that the signature method missed.

**Bottom line:** no single defense is enough. The strongest protection combines several
layers. This is exactly how real security teams protect their organizations.

## Why it matters
This project shows that **layered defense works** and pinpoints *where* organizations
should invest their effort — because the cheap "fingerprint" method alone is not enough.
The same techniques are used to protect banks, governments, and companies from exactly
this type of credential-stealing malware.

## Ethics and safety
All testing happened **on our own computer, in an isolated environment, using our own
typing**. No other person's device or data was ever involved. The goal is **defense** —
helping people and organizations stay safe — not harm.

## One-line takeaway
> "We proved that catching keyloggers requires more than one line of defense, and we
> measured exactly where the gaps are — so defenders know where to focus."
