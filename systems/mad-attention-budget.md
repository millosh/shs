# How duplicate reviews consume a shared attention budget

MAD systems note · 19 December 2026

A person reviews 24 prompts. In one run those reviews settle 17 distinct incidents. In another they settle 24. At the same review capacity, 13 unfinished incidents fall to six. What changed was where the system recognized that two requests were about the same decision.

## The boundary of a feedback loop

A local process sees an alarm. A group recognizes that several alarms have one cause. During a partition each side can reach the same conclusion independently and still submit a duplicate. If both can reach the same person's inbox, that inbox has information the separate groups lack. It can compare the two requests before the person spends time on them.

This is a distinct systems function. It requires a shared decision identity and a place where the reports meet. Neither implies that the inbox controls the services. A disconnected inbox, conflicting reports or different recipients would change the problem.

## A controlled comparison

In the [simulation](https://github.com/millosh/mad/blob/3d520b25369e69b00fcc1e05accf13e13466e7f5/experiments/population15.py), 1,000 modules form ten groups. Each faces three repair events and three expansion events. One standing grant per applicable group action covers the repairs. Each expansion needs a human decision. In two of the three expansion waves, a partition lets both halves of each group submit separate requests. Both halves retain access to the review queue.

| Quantity | Merge within each partition | Also merge at inbox |
| --- | ---: | ---: |
| Expansion decisions needed | 30 | 30 |
| Prompts queued | 50 | 30 |
| Reviews performed | 24 | 24 |
| Second reviews of settled incidents | 7 | 0 |
| Distinct expansion decisions | 17 | 24 |
| Incidents unresolved at deadline | 13 | 6 |
| Waiting, summed over module events | 24,900 | 22,000 |

Merging removed 20 queued prompts. Only seven of those would have consumed a review. The other 13 would have expired. Treating every avoided prompt as saved human work would overstate the benefit. All 24 review slots were used in both cases. More of them produced a distinct decision.

## An independent count of available reviews

Let g be the number of groups and c the number of reviews per tick. Under the inbox policy the three expansion waves arrive at ticks 6, 16 and 30. A prompt expires at age 12. The reviewer is away on ticks 6 through 13. All groups have the same deadline within a wave. Earlier arrivals go first.

1. The first wave can use ticks 14 through 17. It receives **a = min(g, 4c)** reviews.
2. The second wave can use ticks 16 through 27. The first wave takes max(0, a − 2c) of those slots. The second receives **b = min(g, 12c − max(0, a − 2c))** reviews.
3. The last wave has no overlap. It receives **d = min(g, 12c)** reviews.

Thus the number unresolved is **3g − a − b − d**. The [test](https://github.com/millosh/mad/blob/3d520b25369e69b00fcc1e05accf13e13466e7f5/experiments/test_mad15.py) checks this expression against the queue for nine combinations of group count and capacity. In this schedule all requests meet their deadlines exactly when g ≤ 4c. The short first window binds even if the reviewer has ample idle time later.

At g = 100 and c = 4, the three waves get 16, 40 and 48 reviews. That leaves 196 unfinished expansions. The 300 repairs were covered separately. Once duplicates are removed, a larger population still needs more decision capacity, different timing, or a change in what may be delegated. A change in authority needs its own justification.

## What would disprove the policy's usefulness?

The model assumes identical meaning for matching incident, group, action and authority epoch. Suppose one group reports that it is safe to restart while another reports unsaved work. A shared label could conceal a contradiction. A future experiment should compare blind merging with keeping both reports under one decision and explicitly surfacing the conflict. Measure incorrect approvals and missed objections alongside reviews and waiting time.

The model uses equal-cost reviews and synthetic ticks. It measures neither cognitive effort in minutes nor the quality of real human judgment. The [192 cases](https://github.com/millosh/mad/blob/3d520b25369e69b00fcc1e05accf13e13466e7f5/experiments/attention.csv) and [experiment log](https://github.com/millosh/mad/blob/3d520b25369e69b00fcc1e05accf13e13466e7f5/docs/results.md) give the conditions for reproduction. This study extends the earlier [reconstruction question](mad-reconstruction.md) to the human decisions a service needs before it can resume.
