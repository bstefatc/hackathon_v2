# Topic workspace

The five-step path from conflicting pages to a verified card: Sources, Classes, Draft, Review and verify, Print. Includes the model failure states.

> **Status: DRAFT mock, for review.** Gate A (Business Statement) and Gate B (Technical Solution Overview) are **not approved**; no approver or date is recorded. Everything shown is synthetic: the model is a recorded replay, the hall data is written for the prototype, and roles are played with a switcher. Nothing here is evidence of customer behaviour.

## sources conflict

Step 1, Sources. A content editor sees both pages side by side but cannot choose: the button is disabled with the reason.

![Step 1, Sources. A content editor sees both pages side by side but cannot choose: the button is disabled with the reason.](1-sources-conflict.png)

Phone width (390 px): [1-sources-conflict--mobile.png](1-sources-conflict--mobile.png)

## sources resolved

Step 1, Sources. A setup technician chose HOL-90000. The decision is recorded and the topic can move on.

![Step 1, Sources. A setup technician chose HOL-90000. The decision is recorded and the topic can move on.](2-sources-resolved.png)

## classes suggested

Step 2, Classes. Each claim is classed; the safety-critical item is locked by the keyword floor.

![Step 2, Classes. Each claim is classed; the safety-critical item is locked by the keyword floor.](3-classes-suggested.png)

Phone width (390 px): [3-classes-suggested--mobile.png](3-classes-suggested--mobile.png)

## draft not started

Step 3, Draft. Assist is in replay mode. Request a draft or build it by hand.

![Step 3, Draft. Assist is in replay mode. Request a draft or build it by hand.](4-draft-not-started.png)

## draft grounded

Step 3, Draft. Every line cites a quote from the chosen source and passed the grounding check.

![Step 3, Draft. Every line cites a quote from the chosen source and passed the grounding check.](5-draft-grounded.png)

Phone width (390 px): [5-draft-grounded--mobile.png](5-draft-grounded--mobile.png)

## review blocked

Step 4, Review. Lines are ticked, but verifying is blocked until the Quality reviewer records the safety list v2 review.

![Step 4, Review. Lines are ticked, but verifying is blocked until the Quality reviewer records the safety list v2 review.](6-review-blocked.png)

Phone width (390 px): [6-review-blocked--mobile.png](6-review-blocked--mobile.png)

## review verified

Step 4, Review. Verified: the stamp shows the date checked, valid-until date and the role that checked it.

![Step 4, Review. Verified: the stamp shows the date checked, valid-until date and the role that checked it.](7-review-verified.png)

## print preview

Step 5, Print. A5 card, front and back, previewed at paper size before printing.

![Step 5, Print. A5 card, front and back, previewed at paper size before printing.](8-print-preview.png)

Phone width (390 px): [8-print-preview--mobile.png](8-print-preview--mobile.png)

## state seeded wrong draft rejected

Failure state: the model returned a wrong draft. The grounding check rejected it and no draft was saved.

![Failure state: the model returned a wrong draft. The grounding check rejected it and no draft was saved.](9-state-seeded-wrong-draft-rejected.png)

Phone width (390 px): [9-state-seeded-wrong-draft-rejected--mobile.png](9-state-seeded-wrong-draft-rejected--mobile.png)

## state breaker open

Failure state: three model failures open the breaker. ASSIST OFF, Request disabled, hand-build still works.

![Failure state: three model failures open the breaker. ASSIST OFF, Request disabled, hand-build still works.](10-state-breaker-open.png)

Phone width (390 px): [10-state-breaker-open--mobile.png](10-state-breaker-open--mobile.png)

