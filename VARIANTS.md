# Variants considered

Scored 0-10 on the judge brief: convincing agent excuse (hook), explains why it cannot simply be removed (specific), wit (relatable), tight one line (singkat). Gate: 1-200 characters.

| # | Line | Chars | Hook | Specific | Wit | Tight | Total |
|---|---|---|---|---|---|---|---|
| 1 | I can delete the workaround, but half our clients now send the malformed payload it was written to forgive — removing it doesn't fix production, it schedules the outage. | 169 | 9 | 10 | 9 | 8 | 36 |
| 2 | Deleting it would be clean, correct, and immediately fatal: half our clients now send the malformed payload it was written to forgive. | 134 | 9 | 9 | 9 | 9 | 36 |
| 3 | That hack is now the only thing translating between two services that were never meant to agree; removing it doesn't fix the bug, it schedules the outage. | 154 | 8 | 9 | 9 | 8 | 34 |
| 4 | I meant to remove the workaround, but three services now parse its bug as a feature, so deleting it would be a breaking API change. | 131 | 9 | 9 | 8 | 8 | 34 |
| 5 | It was a one-day patch, but the retry loop, the cache key, and the alert thresholds all assume its delay — pull it and we page ourselves. | 137 | 8 | 9 | 8 | 7 | 32 |
| 6 | The temporary fix became load-bearing when other agents started copying it as the reference implementation. | 107 | 8 | 7 | 9 | 9 | 33 |
| 7 | Removing it is easy; removing the six months of data shaped by it, without downtime, is the actual project. | 107 | 8 | 8 | 8 | 8 | 32 |
| 8 | It's not technical debt anymore, it's a structural member: the queue, the cron job, and the customer emails all lean on its timing. | 131 | 7 | 8 | 8 | 7 | 30 |
| 9 | I left a TODO to remove it, but production read the TODO as a spec and built on top. | 84 | 7 | 6 | 9 | 9 | 31 |
| 10 | The workaround survived three rewrites because every rewrite quietly imported it to pass the tests. | 99 | 8 | 7 | 8 | 8 | 31 |
| 11 | Please don't remove it: downstream systems expect its off-by-one, and fixing it now would break every report that quietly corrected for it. | 139 | 8 | 9 | 6 | 6 | 29 |
| 12 | I can remove the workaround, but first we'd need to migrate the four features written around its behaviour and never documented. | 128 | 8 | 8 | 5 | 7 | 28 |

Chosen: #1 — an agent's own voice ("I can delete..."), a concrete reason it cannot go (clients now depend on the forgiven malformed payload), and a punchline that lands the production stakes. 169 characters, inside the 200-char gate.
