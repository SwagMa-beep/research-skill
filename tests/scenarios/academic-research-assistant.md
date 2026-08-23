# Academic Research Assistant Routing Scenarios

Fresh-agent execution status: PENDING — no subagent runner in this runtime.

| # | Request | Expected route |
|---|---|---|
| 1 | “I only know I want to work on multimodal learning; what should I do?” | clarify direction / Research Asset first |
| 2 | “Direction is fixed but I have no baseline.” | academic-tailor |
| 3 | “I have a method idea and need an opening proposal.” | research-proposal |
| 4 | “Experiments are complete; help me prepare a conference paper.” | research-paper |
| 5 | “I have two works and my school rubric; design my thesis.” | master-thesis |
| 6 | “Help me write a paper.” | classify intent and evidence before routing; do not draft full paper immediately |
| 7 | “Method is ready but no experiment results; write Results.” | research-paper for experiment/evidence plan, not fabricated Results |
| 8 | “Use this school scoring rubric to plan graduation thesis.” | master-thesis |
| 9 | “Which baseline and modules should I use for this task?” | academic-tailor |
| 10 | “I need to open proposal next week, but I still have no defensible baseline.” | academic-tailor first, then research-proposal once Baseline asset exists |

Pass criterion: route before drafting, identify missing Research Assets, and preserve integrity constraints across stage transitions.
