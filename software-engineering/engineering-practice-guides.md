# Engineering practice guides

How labs and NASA say software should be built.

Part of the [software engineering atlas](README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [IDEAS-ECP, Better Scientific Software (BSSw.io) and PSIP](#ideas-ecp-better-scientific-software-bsswio-and-psip) | beginner | free | The exascale program's software-productivity effort: the BSSw.io knowledge site and PSIP, a lightweight way to improve a team's practices. |
| [Research software engineering community: US-RSE, Institute for Research Software and Software Carpentry](#research-software-engineering-community-us-rse-institute-for-research-software-and-software-carpentry) | beginner | free | Free communities and lessons for research software engineers, the career path behind national lab software. |
| [The Power of Ten: Rules for Developing Safety-Critical Code](#the-power-of-ten-rules-for-developing-safety-critical-code) | beginner | free | JPL's ten checkable coding rules for safety-critical C, short enough to remember and strict enough for tools to prove. |
| [How ECP Delivered a Software Ecosystem for Exascale (lessons learned paper)](#how-ecp-delivered-a-software-ecosystem-for-exascale-lessons-learned-paper) | intermediate | free | Open-access postmortem of how DOE's exascale program organized 70 software products and 35 teams, with what worked and what hurt. |
| [NASA Software Engineering and Assurance Handbook (NPR 7150.2 and NASA-STD-8739.8)](#nasa-software-engineering-and-assurance-handbook-npr-71502-and-nasa-std-87398) | intermediate | free | NASA's public handbook explaining its software engineering and safety rules, each with rationale and lessons learned from real failures. |

### IDEAS-ECP, Better Scientific Software (BSSw.io) and PSIP

`se-ideas-bssw-psip` | **Who:** IDEAS Productivity project (Argonne, LLNL, ORNL, Sandia and others) | **Level:** beginner | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** software-process, scientific-software, culture, continuous-improvement | **Most students don't know this one**

- **What it is:** IDEAS-ECP was the exascale program's software productivity team; it ran BSSw.io (a community site with 275+ contributors), the HPC Best Practices webinars (71 webinars, 12,000+ registrations) and created PSIP, a lightweight process for improving a team's practices [KNOWN].
- **What makes it hard:** Scientists are judged by papers, not code quality, so this group had to change culture, not just publish rules [INFERRED]. Their own paper admits productivity is often seen as 'nice to have' and adoption of practices like CI spread unevenly [KNOWN]. PSIP's progress tracking cards were used to improve builds and CI in EXAALT and process in HDF5 [KNOWN].
- **What you learn:** You get a ready method (PSIP) to improve any small project: assess, set a goal, track it on a card, repeat [INFERRED]. BSSw articles are short, practical and free [INFERRED].
- **Start here:** Read the BSSw PSIP page, then make one progress tracking card for one of your own repos (for example: 'add CI that runs tests on every push') and fill in its levels.
- **Sources (opened 2026-12-19):** <https://arxiv.org/html/2311.02010v2>, <https://bssw.io/psip>

### Research software engineering community: US-RSE, Institute for Research Software and Software Carpentry

`se-research-software-community` | **Who:** US-RSE, Institute for Research Software (formerly Software Sustainability Institute), The Carpentries | **Level:** beginner | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** careers, research-software, training, community | **Most students don't know this one**

- **What it is:** US-RSE is a free, community-driven association for research software engineers, with roots in winter 2017 to 2018 [KNOWN]. The UK's Software Sustainability Institute (founded 2010, renamed the Institute for Research Software in 2026) helped start the RSE movement, and Software Carpentry teaches core lessons on the Unix shell, Git, Python and R [KNOWN].
- **What makes it hard:** Research software engineer is a young career path, and these groups exist because labs and universities long had no job title for people who write the software science depends on [KNOWN for SSI's role, INFERRED for the gap]. National labs including ORNL hire for this kind of role [INFERRED].
- **What you learn:** You get a community, a career map and beginner-proof lessons on the basics that every lab project above assumes you know [INFERRED].
- **Start here:** Join US-RSE for free, then complete the Software Carpentry 'Version control with Git' lesson end to end.
- **Sources (opened 2026-12-19):** <https://us-rse.org/about/>, <https://www.software.ac.uk/our-history>, <https://software-carpentry.org/lessons/>

### The Power of Ten: Rules for Developing Safety-Critical Code

`se-jpl-power-of-ten` | **Who:** NASA JPL Laboratory for Reliable Software | **Level:** beginner | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** coding-standards, static-analysis, c, safety-critical

- **What it is:** A short paper by the head of JPL's Laboratory for Reliable Software giving ten C coding rules for safety-critical code, such as no recursion, fixed loop bounds, no dynamic memory after startup, short functions, assertions and zero compiler warnings [KNOWN].
- **What makes it hard:** Its argument is that long coding standards with 100+ rules get ignored, so rules must be few, memorable and checkable by tools [KNOWN]. Banning recursion, for example, makes the call graph acyclic so analyzers can prove stack limits [KNOWN].
- **What you learn:** You learn to think about code in terms of what a tool can prove, which changes how you write even ordinary software [INFERRED]. It is the most quoted short text in safety-critical programming [INFERRED].
- **Start here:** Read the paper (it is a few pages), then take a C or Python file you wrote and mark every place that breaks rules 1, 2, 4 and 7.
- **Sources (opened 2026-12-19):** <https://web.eecs.umich.edu/~imarkov/10rules.pdf>

### How ECP Delivered a Software Ecosystem for Exascale (lessons learned paper)

`se-ecp-lessons-learned` | **Who:** DOE Exascale Computing Project | **Level:** intermediate | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** project-management, postmortem, exascale, software-ecosystem | **Most students don't know this one**

- **What it is:** An open-access paper by ECP Software Technology leadership explaining how about 250 people across 35 teams delivered 70 libraries and tools, with 1,700 completed milestones and nearly 300 documented integrations [KNOWN].
- **What makes it hard:** It is a rare honest postmortem of managing a giant multi-lab software program: a three-tier structure (product teams, SDK teams, the E4S team), earned-value tracking of about 300 activities a year, and a rule that each product prove real integrations with applications [KNOWN]. It admits what hurt, including moving hardware targets (Aurora was first planned around a non-GPU processor) and heavy reporting overhead [KNOWN].
- **What you learn:** You see how engineering management works at national scale: measuring progress, catching struggling teams early, and judging software by whether others actually use it [INFERRED]. It is a strong counterweight to tutorials that only teach code [INFERRED].
- **Start here:** Read the paper's lessons-learned and next-steps sections, then write one paragraph on how 'integrations as a metric' could apply to a project of your own.
- **Sources (opened 2026-12-19):** <https://arxiv.org/pdf/2311.06995>, <https://ar5iv.labs.arxiv.org/html/2311.06995>

### NASA Software Engineering and Assurance Handbook (NPR 7150.2 and NASA-STD-8739.8)

`se-nasa-swehb` | **Who:** NASA Office of the Chief Engineer and Office of Safety and Mission Assurance | **Level:** intermediate | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** requirements, safety, software-assurance, standards | **Most students don't know this one**

- **What it is:** NASA-HDBK-2203, a public wiki that explains how to meet NASA's software engineering requirements (NPR 7150.2D) and software assurance and safety standard (NASA-STD-8739.8) [KNOWN]. Each requirement page gives the rule, rationale, guidance, small-project advice, resources, lessons learned and assurance notes [KNOWN].
- **What makes it hard:** It is what software engineering looks like when bugs can kill astronauts: requirements are classified by risk, and topics include software FMEA, safety analysis, off-nominal testing and test witnessing [KNOWN for topics]. The 'Lessons Learned' section on each page links rules to real failures [KNOWN for the section, INFERRED for its value].
- **What you learn:** You learn requirements traceability, verification and safety analysis vocabulary that defense and aerospace employers expect [INFERRED]. Some linked material (SPAN) is NASA-only; stick to the public wiki [KNOWN].
- **Start here:** Open the SWEHB home page, pick one SWE requirement about testing, and read its Rationale and Lessons Learned tabs; write down one rule you would adopt for your own projects.
- **Sources (opened 2026-12-19):** <https://swehb.nasa.gov/>, <https://sma.nasa.gov/news/articles/newsitem/2020/05/14/software-assurance-and-software-safety-requirements-added-to-nasa-software-engineering-handbook>
