# Contributing to ethics-check-nv

Thank you for your interest in contributing.

## License of contributions

This project is distributed under the **Kaufmann Law Ethics Tool License v1.0**, a non-commercial public-benefit license (see `LICENSE.md`). By submitting a pull request, issue, comment, or any other contribution, you agree that:

1. Your contribution is licensed to the project under the same Kaufmann Law Ethics Tool License v1.0, including its prohibition on monetization.
2. You have the right to license the contribution under those terms (you are the author, or you have permission from the rightsholder).
3. The project maintainer (Joel Kaufmann / Kaufmann Law) may incorporate, modify, or decline your contribution at the maintainer's discretion.

This is sometimes called an "inbound = outbound" contribution model. It tracks GitHub's default expectation under their Terms of Service Section D.6.

## Developer Certificate of Origin

Each commit should be signed off using `git commit -s` to certify compliance with the Developer Certificate of Origin v1.1 (https://developercertificate.org/). The sign-off appends a line of the form:

    Signed-off-by: Your Name <you@example.com>

## What kinds of contributions are welcome

- Corrections to citations of Nevada authority (NRPC, SCR, NRS, Nevada Formal Ethics Opinions, published Nevada appellate decisions).
- Updates reflecting newly issued or amended rules and opinions, with citations to the primary source.
- Improvements to the rule-application logic, prompt structure, or skill metadata.
- Improvements to documentation.

## What is not welcome

- Substantive legal advice for specific matters or specific clients.
- Personally identifiable information, client identifiers, privileged communications, or work product, in any form (issues, PRs, commit messages, examples, test fixtures).
- Citations to non-Nevada authority presented as primary Nevada authority.
- Code or content that would convert this project into, or facilitate, a Monetized offering as defined in `LICENSE.md` § 1.

## How to contribute

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/short-description`).
3. Make your changes. Keep PRs focused; one logical change per PR.
4. Verify any cited authority against the primary source. Do not introduce hallucinated citations.
5. Sign off your commits (`git commit -s -m "..."`).
6. Open a pull request describing the change and citing the primary authority for any rule or opinion updates.

## Issue reporting

When opening an issue, please include:

- The behavior you observed.
- The Nevada authority you believe is implicated.
- A generic, abstracted hypothetical illustrating the issue (no real client facts).

## Maintainer

Joel Kaufmann, Kaufmann Law.
