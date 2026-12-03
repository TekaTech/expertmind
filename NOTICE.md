# Notice

Read together with [LICENSE](LICENSE). ExpertMind is MIT-licensed: free to use, adapt,
fork, redistribute and ship, including in commercial and client work, provided the
copyright notice is kept. The license covers the entire repository - skill definition,
documentation, frameworks, templates, cases and scripts.

## Trademarks

"ExpertMind", "ExpertMind™" and "Design Journey Engine" are trademarks of Jack Qiu.

The MIT license grants rights in the work, not in the names. You may reuse, adapt and
redistribute the content freely, but a derived product should not be presented as
ExpertMind itself or as an official edition of it.

## Knowledge sharing

The project claims no ownership of the disciplines, their mental models, the theories, or
the public knowledge that inspired its thinking models. Mathematics, physics, engineering,
supply chain, strategy, finance and programming belong to their fields.

ExpertMind's contribution is the assembly: the seven-stage journey, the evidence
standards attached to each lens, and the requirement that a solution be modifiable and
explainable. That assembly is what the license covers.

## Human assistance, not professional advice

ExpertMind assists human decision-makers. It structures how a solution is constructed;
it does not supply domain expertise, measurements, certification or judgment.

Users remain responsible for engineering validation, regulatory compliance, financial
decisions, legal interpretation, safety reviews, and production deployment.

Nothing produced with this framework is a substitute for independent professional review,
testing, certification, peer review or certified expertise. This is especially strict for
safety-critical work - structural, medical, aerospace, electrical, automotive and
industrial control - where a recommendation from any language model must be verified by a
qualified professional before it influences a physical system.

## Accuracy of examples

The examples in `examples/` are simplified reconstructions written to teach the construction
approach. They are not records of the original deliberations, they omit constraints and
failures, and their figures are approximate. Do not cite them as engineering or historical
sources. The robotics example is a hypothetical worked example, not a product record.

## Names and marks in the examples

Louvre, SpaceX, Falcon, Merlin, Toyota, Amazon, Dyson, Apple, NASA and Apollo are names,
trademarks or registered trademarks of their respective owners. They appear here in an
editorial and educational context only.

This project is not affiliated with, endorsed by, sponsored by or connected to any of
those organisations, and nothing here should be read as their statement or approval.

## Data handling

The skill is static text. It contains no network calls, no telemetry, no analytics and no
code that executes at runtime beyond an optional repository validator
(`scripts/validate.py`, which only reads files in this repository).

Anything you paste into a conversation stays inside the agent host you are using, and is
governed by that host's terms and privacy policy - not by this repository. Do not paste
material you are not permitted to share with that host.

## Third-party dependencies

The repository has no runtime dependencies. The CI workflow uses only the Python standard
library and GitHub-hosted actions.

## Reporting

Corrections to cases, factual errors and licensing questions: open an issue. Security
concerns: see [SECURITY.md](SECURITY.md).
