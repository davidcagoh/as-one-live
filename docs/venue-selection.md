# Venue Selection and Submission Contract

Status: approved by the root orchestrator as the drafting target,
2026-12-07. This document does not record approval to submit. The final
release gate still requires the author to confirm submission and the
ARR service-contributor requirement.

Source cutoff: 2026-12-07. Venue rules change; recheck the official pages
immediately before submission.

## Recommendation

**Primary: ACL 2027, long paper, with the main conference theme track
selected.** Submit through the January 2027 ARR cycle and, if the reviews
support it, commit the paper to ACL 2027. This is the strongest fit because
the theme explicitly invites work on human-versus-model diversity and
convergence in generative models, while ACL's empirical NLP audience can
evaluate the matched-start protocol and trajectory analysis.

**Fallback: CogSci 2027, six-page research paper.** CogSci has the better
audience for the semantic-world interpretation and the human baseline, but
its scope requires a specific, substantial theory of cognition, mechanisms,
or representations. The current two results can support that framing; a
generic LLM benchmark framing risks desk rejection. Its six-page limit,
including figures and any appended material, is the binding cost.

The fallback is a **branch, not an insurance copy**:

- ARR forbids a paper under review at ARR from being under review at another
  conference. ACL's 2027 notification date is still TBD, and CogSci's deadline
  is February 1, 2027.
- Therefore CogSci 2027 is available only if ACL is not submitted, or if the
  ACL submission is withdrawn before the CogSci deadline. It is not available
  as a concurrent backup while ARR reviews the paper.
- If ACL is submitted and remains under review, the next fallback must be a
  venue with a later cycle. That choice is outside this memo because no later
  official CFP has yet been verified.

## Why ACL Is Primary

| Paper component | ACL 2027 fit | CogSci 2027 fit |
| --- | --- | --- |
| C1: model dyads converge faster than the historical human baseline on fixed starts | Strong: empirical NLP, model analysis, and human-versus-model behavior; the ACL theme explicitly includes comparative human/model diversity. The claim is still exploratory, so the paper must not present it as a universal semantic-world result. | Conditional: plausible if framed as evidence about shared representations and the mechanism by which word associations constrain search. Current C1 is not a controlled human replication. |
| C2: GLM self-play has higher fixed-start path efficiency than historical human play | Strong: a supported, narrow behavioral/model-analysis contribution with a clear metric and robustness checks. | Conditional but potentially distinctive: path efficiency can be framed as evidence for a representational/search mechanism. The paper must explain why this bears on cognition, not only on benchmark performance. |
| Methods: simultaneous play, fixed starts, 16-round cap, MiniLM/Word2Vec/GloVe measures | Strong: ACL has semantics, cognitive modeling and psycholinguistics, and model-analysis areas. | Strong if explained as an experimental probe of semantic association; otherwise it reads as an NLP pipeline. |
| Interpretation: different semantic worlds versus different exploration/search | Set as a bounded interpretation, not a proven mechanism. ACL's human/model diversity theme makes this a useful contribution without requiring a complete cognitive theory. | This is the more natural disciplinary audience, but it raises the evidential bar. PRH remains an open question and must not become a claim. |
| Two-result scope | Suitable for an eight-page long paper with methods, robustness, and limitations. Avoid padding into a broad benchmark study. | Suitable for six pages only after compression. Three figures plus protocol details create a real page-pressure risk. |

The ACL fit is not based on reputation. It is based on the current theme's
explicit human-versus-model-diversity scope and the paper's primary evidence:
model behavior under a language/semantic task plus a trajectory analysis.

## Primary Submission Contract: ACL 2027

### Deadline and path

- **ARR submission:** January 4, 2027, 11:59 PM UTC-12 (AoE), for long or
  short papers.
- **Nearest realistic fit deadline from 2026-12-07:** 28 days.
- ACL uses two-stage review: submit to the January 2027 ARR cycle, receive
  reviews and a meta-review, then commit the reviewed paper to ACL 2027.
- The ACL 2027 commitment deadline is March 15, 2027; the notification date is
  TBD in the current call.
- The ACL site says theme-track submissions may be long or short.
- ACL will consider main-conference submissions not selected for the main
  program for Findings.

### Format and page counting

- Use the official ACL style, with the template's `[review]` option enabled.
  Do not modify the supplied style files or use another conference's template.
- Long paper: at most **8 pages of content** through the conclusion.
- Required **Limitations** section after the conclusion, before references,
  may use unlimited space and must not introduce methods, experiments, or
  results.
- Optional **Ethical considerations** section after the conclusion may use
  unlimited space.
- References are unlimited.
- Appendices come after references, are unlimited in pages, and must use the
  required two-column format. Reviewers are not required to read them.
- Accepted final versions receive one additional content page: up to 9 pages
  for long papers.

### Anonymity and preprints

- Two-way anonymized review.
- Remove author names and affiliations; use third-person self-citations.
- Anonymize supplementary material and repository links. Tracking links such
  as Dropbox links are prohibited.
- Non-anonymous preprints are allowed beginning with the 2024 ARR policy, but
  preprint status must be declared at submission.

### Artifact and data policy

- Code and data are encouraged, not mandatory; there is no required artifact
  badge in this call.
- Software and data should be uploaded as separate anonymized `.tgz` or `.zip`
  archives, or supplied through properly anonymized repository links.
- Material critical to evaluating the claims must be in the main paper.
- ACL's publication-ethics policy requires artifacts promised as available to
  be available by publication.

### Generative-AI disclosure

- Generative-AI use for writing or coding, including its scope, must be
  disclosed in the Responsible NLP checklist and detailed in Acknowledgements.
- Generative content, including AI-assisted low-novelty text or new ideas, must
  be disclosed under the ACL publication-ethics policy.
- The LLM players are part of the research methodology. Model identities,
  prompts/protocol, settings, and role in producing the reported traces must
  be described in the paper even apart from authoring disclosure.

### Operational gate

The 2027 ARR sustainable-reviewing policy adds a major operational gate:
each submission should nominate a qualified service contributor, can nominate
that person for at most two submissions, and must have the contributor register
within 48 hours after the deadline. Without one, review is not guaranteed and
the submission may enter the lottery pool.

All authors also need complete OpenReview profiles with ORCID and affiliation.
Confirm a qualified contributor and profile readiness before relying on the
January 4 deadline.

### Proposed ACL layout constraint

The current scaffold is a one-column `article` with an attributed author block,
so it cannot be used unchanged.

| Region | Target page budget |
| --- | ---: |
| Title, anonymized author block, abstract | 0.30 |
| Introduction: question, two results, contribution boundary | 0.80 |
| Related work: semantic convergence, human/model comparison, path measures | 0.60 |
| Protocol and measures, including fixed-start control and evidence status | 1.40 |
| Result 1, cumulative convergence, Figure 1 | 1.30 |
| Result 2, path-efficiency definition, robustness, Figures 2-3 | 1.80 |
| Interpretation and discussion of competing explanations | 1.10 |
| Conclusion | 0.30 |
| **Content subtotal** | **7.60** |
| **Buffer** | **0.40** |

Place the required Limitations section after the conclusion and keep it outside
the eight-page budget. Keep the three figures vector-based and combined near
one page. Put secondary tables and reproduction detail in appendices, but keep
the protocol, evidence qualification, primary estimates, and key robustness
checks in the main text. The first hard check is that the conclusion ends by
page 8; the second is that the PDF uses the official ACL style without spacing,
font, margin, or column hacks.

## Fallback Contract: CogSci 2027

### Deadline and format

- **Submission deadline:** February 1, 2027, at the official UTC-11 midnight
  cutoff.
- Nearest deadline from 2026-12-07: 56 days.
- Research papers are submitted through PCS.
- Initial paper: at most **6 pages total**, including the title, abstract, body,
  figures, tables, and any appended material. References and the declaration
  of generative-AI use are outside the six-page limit.
- Mandatory two-column CogSci template; changing margins, spacing, or font size
  or exceeding six pages causes desk rejection.
- Anonymized PDF filename convention:
  `<first2wordsintitle_Date.pdf>`.
- Camera-ready deadline: May 7, 2027.
- The conference is in person. If accepted, at least one author must
  pre-register and attend for the submission to remain in the program and
  proceedings.

### Scope, anonymity, and supplements

- Scope requires a specific, substantial contribution concerning mechanisms
  and/or representations of mind/brain or other intelligent systems.
- Six-page papers are strictly double-blind. Avoid self-references that reveal
  identity.
- Non-anonymous preprints are allowed, but do not broadly advertise them from
  the February deadline through decisions.
- Appendices included in the paper count within the six pages. External
  supplemental material must be anonymized, but reviewers are not required to
  inspect it; critical analysis must remain in the paper.

### Publication, artifact, and disclosure

- CogSci proceedings are not considered archival, so the work may later be
  expanded for a journal.
- Accepted authors may publish the full paper or only the abstract in the
  proceedings.
- A full proceedings contribution requires a CC-BY license in final form.
- There is no mandatory artifact-review process. Open-data/code links are
  permitted when anonymized; the current call does not require a repository.
- AI tools cannot be authors. AI use in developing the project or manuscript
  must be described transparently and in detail in Methods or Acknowledgements,
  including tool name, version where applicable, and purpose. Grammar and
  spelling assistance is exempt.

### Proposed CogSci layout constraint

The scaffold must compile to a six-page, two-column paper with the official
`cogsci.sty`. It should default to `anonymize=true`.

| Region | Target page budget |
| --- | ---: |
| Title, anonymized author block, abstract | 0.30 |
| Introduction: human/model semantic-world question and two claims | 0.70 |
| Brief related work and theoretical frame | 0.55 |
| Protocol, fixed-start control, semantic measures | 1.25 |
| Result 1, Figure 1 | 1.00 |
| Result 2, Figures 2-3, bounded robustness | 1.35 |
| Interpretation, alternatives, and limitations | 0.70 |
| Conclusion | 0.15 |
| **Planned content** | **6.00** |

This schedule has no slack. If the fallback becomes primary, cut related-work
breadth, protocol implementation details, secondary model-pair diagnostics,
and appendices before touching the two headline results. The main text must
state why the path-efficiency result informs a theory of semantic
representation or search. If that bridge cannot be made in one clear
paragraph, CogSci is not the right venue.

## Alternatives Considered

| Venue | Current contract | Decision |
| --- | --- | --- |
| ACL 2027 | 8-page long / 4-page short content limits; ARR January cycle; ACLPUB template; two-way anonymized; optional anonymized code/data; full disclosure; archival proceedings | **Primary.** Best current theme and audience fit, with enough room for two results and robustness. Risk is the new service-contributor gate and a demanding 28-day schedule. |
| CogSci 2027 | 6 pages total including appendices; references and AI declaration excluded; mandatory CogSci template; strict double-blind; no required artifact; detailed AI disclosure; non-archival proceedings and optional abstract-only publication | **Fallback.** Best cognitive-science audience and human-cognition framing, but requires a stronger theory bridge and severe compression. |
| ICML 2027 | Abstract January 14; full paper January 22; 8-page main body; unlimited references, impact statement, appendices; mandatory AI Disclosure Statement and impact statement; anonymized code/data encouraged; archival PMLR proceedings | **Not recommended.** The timing is later than ACL but still near, and the paper would need a stronger machine-learning method or evaluation contribution. A two-result behavioral study is a weaker fit for ICML's stated contribution and reviewing criteria. |

## Official Sources Checked

All pages accessed 2026-12-07.

| Source | What it establishes |
| --- | --- |
| [ACL 2027 Main Conference Call](https://2027.aclweb.org/calls/main/) | January 4 ARR deadline, two-stage review, long/short paper limits, themes, Findings route, required sections, template and disclosure links |
| [ARR Call for Papers](https://aclrollingreview.org/cfp) | Current ARR scope, exact page counting, anonymity rules, multiple-submission policy, supplementary-material and disclosure rules, service requirements |
| [ARR Authors Guidelines](https://aclrollingreview.org/authors) | OpenReview workflow, required profiles, checklist timing, templates, preprints, review and commitment process |
| [ARR Common Submission Problems](https://aclrollingreview.org/authorchecklist) | Desk-rejection risks, formatting checks, Limitations section, checklist requirements |
| [ARR Service Qualifications](https://aclrollingreview.org/qualifications) | Qualified service-contributor criteria and related-venue recognition |
| [ARR Dates and Venues](https://aclrollingreview.org/dates) | January 2027 cycle and ACL 2027 commitment context |
| [ACL Publication Ethics Policy](https://www.aclweb.org/adminwiki/index.php/ACL_Policy_on_Publication_Ethics) | Generative-assistance, integrity, artifact-availability, licensing, and authorship rules |
| [ACLPUB Formatting Guidelines](https://acl-org.github.io/ACLPUB/formatting.html) | Official ACL template, page-counting mechanics, limitations and appendix placement |
| [CogSci 2027](https://cognitivesciencesociety.org/cogsci-2027/) | Conference dates and location |
| [CogSci 2027 Submissions](https://cognitivesciencesociety.org/submissions/) | November 20-February 1 submission window, six-page format, references, double-blind review, proceedings and page rules |
| [CogSci Submissions FAQ](https://cognitivesciencesociety.org/submissions-faq/) | Scope, strict anonymity, preprints, appendix handling, archival status, AI disclosure |
| [Official CogSci Templates](https://github.com/neilbramley/cogscisoc) | Exact LaTeX style, anonymization switch, page geometry, AI declaration, CC-BY and final-version rules |
| [ICML 2027 Call for Papers](https://icml.cc/Conferences/2027/CallForPapers) | January 14/22 deadlines, 8-page format, double-blind review, AI disclosure, impact statement, archival publication |
| [ICML 2027 Author Instructions](https://icml.cc/Conferences/2027/AuthorInstructions) | Single-PDF requirements, appendices, anonymized supplementary code/data, reproducibility expectations, template constraints |
| [ICML 2027 Generative AI Policy](https://icml.cc/Conferences/2027/UseOfGenerativeAIByAuthors) | Required AI Disclosure Statement and research-methodology disclosure |
| [ICML 2027 Style Files](https://media.icml.cc/Conferences/ICML2027/styles/icml2027.zip) | Official `icml2027` LaTeX package and example paper |

## Applicability Screen

The paper is not a systems paper. The systems-writing guide's 12-page
design/implementation/evaluation blueprint, systems venue table, and systems
reviewer expectations do not control this decision. Its only relevant warning
was checked here: venue rules and AI disclosure policies must be verified
against the current official call. The paper's venue fit comes from lexical
semantics, human/model behavior, cognitive modeling, and model analysis.

## Decision

Use ACL 2027 as the conditional drafting target and prepare the manuscript for
the eight-page long-paper contract. This decision controls layout and
compression only. Submission remains blocked until the author resolves the ARR
service-contributor and OpenReview gates.

CogSci 2027 remains the fallback only if ACL is not submitted or is withdrawn
before the CogSci deadline. Do not submit the paper to both venues.
