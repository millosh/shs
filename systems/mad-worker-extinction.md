# What survives when the last worker stops?

MAD systems note · 26 December 2026

The [earlier reconstruction question](mad-reconstruction.md) has a practical test. Remove every worker and erase its local progress. What precisely must another machine retain?

## A small impossibility argument

Consider two histories of a queue. In one, the next operation has already caused an external effect. In the other it has not. Suppose both histories leave identical surviving records and there is no way to query the affected device. A restarted program gets identical input in both cases. Repeating the operation duplicates the effect in the first history. Skipping it loses the effect in the second. Randomizing the decision cannot guarantee the right result in both histories.

This is a statement about what the surviving evidence distinguishes. It applies even if the replacement has unlimited compute capacity. An idempotent operation, a durable receipt coupled to the effect, or a reliable inquiry to the device changes the premises.

## A constructive case for pure jobs

Let k be the number of outputs in a certified checkpoint, j the number committed locally when the working disk is lost, and n the authorized end. Assume a deterministic suffix, complete input and scheduler state in the checkpoint, compatible code, a valid grant covering the suffix and a functioning way to start the code. A surviving copy is sufficient to compute the final outputs. A replay from that copy performs n − k jobs, of which j − k repeat lost local commits. The other n − j jobs are new.

In the [three-host trial](https://github.com/millosh/mad/blob/ab2cb28f4cec1664e4beac38109bc6cd9aa16dd3/experiments/site18.py) these values were k = 29, j = 45 and n = 60. The first archive served the initial population and went offline. After the last worker stopped, the harness discarded the local working directory. A new process recovered from the second archive on its own disk. Sixteen jobs were repeated and fifteen had never been committed. The resulting 60 outputs matched uninterrupted replay.

The arithmetic describes repeated committed work. It excludes speculative attempts that died before committing, transport costs and time spent verifying evidence. The [test record](https://github.com/millosh/mad/blob/ab2cb28f4cec1664e4beac38109bc6cd9aa16dd3/docs/results.md) also describes the surviving host trigger and the local database used by the new workers. Neither an always-running application worker nor a shared network volume was required.

## What can be replaced?

The storage service and the witness service illustrate different meanings of substitution. Either archive can deliver the same two-party authorization. A second copy changes availability without increasing the number of endorsements. A new witness, in contrast, can produce new evidence. Substituting that witness changes who can influence a decision.

The [standby experiment](https://github.com/millosh/mad/blob/ab2cb28f4cec1664e4beac38109bc6cd9aa16dd3/experiments/standby18.py) therefore makes the substitution rule part of the prior authority. A designated replacement must accept and a registrar must act on independent identities reporting absence. Existing objections survive. A delayed objection from a retired witness can still block an action before local commitment. Distinct observer identities alone cannot show that their observations were independent.

A useful follow-up is to vary checkpoint frequency, failure time and recovery capacity together. Measure work repeated, time without service and the count of operations whose effects remain ambiguous. Those three costs can move in different directions.
