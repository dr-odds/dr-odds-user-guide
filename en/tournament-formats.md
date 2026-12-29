# Backgammon tournament formats, brackets and standings

Open **Lobby → your club → Backgammon → Tournaments** or **Sit & Go**, then open the event. In **Information**, read the format, Backgammon variant, match length and schedule. Use **Matches** for the draw and **Leaderboard** for the standings. For entering, paying and opening your match, see [Sit & Go and tournament participation](tournaments.md).

| Term | What it counts |
|---|---|
| **Seat or table** | An assignment for the two opponents in one match. A bye has one player and no opponent. |
| **Hand or set** | One game on the board. A hand can award more than one match point. |
| **Match score** | Points won in the hands of one match, such as 5–3 in a match to 5. |
| **Tournament round** | A wave of pairings. Each pairing has its own match score and target. |
| **Bracket** | The route a winner or loser takes to another pairing. |
| **Standings** | The ordered list of participants. It can show rank, wins and losses while some places are still pending. |

For example, a **7–1** match win and a **7–6** match win each move one winner through a knockout pairing. In a league each earns **2 tournament points**. The match's score starts fresh at the next table. See [hand scoring and the doubling cube](backgammon-rules.md) and [club rating and XP](data.md) for the other calculations.

## Choose the right event format

| Format shown in Information | What happens when you lose | How the event decides the winner |
|---|---|---|
| **Single elimination** | Your first match loss ends your championship run. A placement match may follow. | Each winner moves up the knockout bracket until the final. |
| **Double elimination** | Your first loss normally sends you to the elimination bracket. Your second ends your championship run. | The last remaining player wins. The grand final may require a second match. |
| **Triple elimination** | You stay in contention through two ordinary losses. The third eliminates you from the championship. | The surviving players move through draw stages for no losses, one loss or two losses. A grand final can run more than once. |
| **Quadruple elimination** | The fourth ordinary loss eliminates you. | The draw can retain players with up to three losses. |
| **Quintuple elimination** | The fifth ordinary loss eliminates you. | The draw can retain players with up to four losses. |
| **League / Round Robin** | An ordinary loss stays in your record. You normally still play the remaining scheduled rounds. | Completed results produce a ranked standings table. A full league schedules each pair once. A limited league runs the selected number of rounds. |
| **Swiss**, if listed on an existing event | An ordinary loss stays in your record and affects later pairing and rank. | The standings after the scheduled rounds decide the result. The draw tries to pair without repeat opponents. |

An ordinary **Sit & Go** uses single elimination and starts when the required seats are filled and any approval or manual draw is complete. The base creation choices are **Single Elimination**, **Double Elimination** and **League**. Use **Triple**, **Quadruple** or **Quintuple Elimination** only where these options appear in the form or on an existing event. Swiss rules apply when an existing event is labeled **Swiss**. A [satellite](#qualify-through-a-satellite) is a single-elimination Sit & Go linked to a main tournament.

## Read a knockout bracket

Open **Matches** and choose the stage and round when those selectors are present. Switch between **List mode** and **Bracket mode** when offered. Pan or zoom to follow the lines. **Winner of** and **Loser of** refer to results of earlier matches. A name can stay unknown until that match finishes. Bracket codes can identify the Winners bracket, an elimination bracket, the grand final or a placement group. A connected card does not tell you whether you may enter yet. Check the table status and your personal assignment.

![Annotated tournament bracket with round labels, connected match cards and the view switch](../media/tournament-bracket-en.png)

### Single elimination example with six players

For an ordinary draw with a fixed roster, the bracket has the next power-of-two number of slots. Six players use **8 slots**. Two draw positions each have one player and no opponent. These are **byes**.

| Stage | What the bracket holds |
|---|---|
| First round | Two played matches and two byes. Four players advance. |
| Semifinals | Two played matches. The two winners advance. |
| Final | One played match. Its winner is champion. |

This example has **5 played championship matches**. A bye advances a seat without a board game or match score. The exact recipients of byes depend on the draw. Late registration or a missing player can change the card from an expected pairing to a confirmed bye.

### What changes in an elimination final with a loss limit

- **Double elimination example.** Ava arrives undefeated and Ben arrives with one loss. If Ava wins the first final, Ben has two losses and Ava wins the event. If Ben wins, both have one loss. They play a second final, which decides the champion.
- **Triple elimination example.** Ava has no losses and Ben has two. Ava needs one win to give Ben his third loss. Ben needs three wins in this final to give Ava three losses. The app publishes additional final pairings as needed. Quadruple and quintuple elimination apply the same principle with their own loss limits.
- **Placement after elimination.** When results or payouts require a lower place to be decided, a **Placement** stage can show additional matches. Losing a championship pairing can still leave a placement assignment. Check **My Dashboard**, **Matches** and the confirmation state of your rank. Shared placement or a missing-player decision can produce a different final rank.

## Read a Round Robin league schedule

In a full league with an even number of entrants, there are **players − 1** rounds. With an odd number, there are **as many rounds as players**. One player rests each round when the field is odd. Each actual pair meets once in a full league with a fixed roster.

For five entrants, one automatic draw can look like this:

| Round | Table 1 | Table 2 | Bye |
|---|---|---|---|
| 1 | B vs E | C vs D | A |
| 2 | A vs E | B vs C | D |
| 3 | A vs D | E vs C | B |
| 4 | A vs C | D vs B | E |
| 5 | A vs B | D vs E | C |

There are **10 played matches**. Each player plays four and rests once. A league bye gives no win, loss, match played or points. A limited league can stop after fewer rounds. If the roster changes through accepted late registration, remaining pairings can be recalculated while completed results stay in the table. Where the authorized organizer uses **Arrange league rounds**, the selected matchups must keep every player to at most one pairing per round and avoid repeat opponents.

## Follow a Swiss event

Swiss is shown here for events already labeled **Swiss**. Later rounds use the current standings to order players for the draw. The draw tries to avoid previous opponents. If the active field is odd, it first looks for a lower-ranked player who has not already had a bye, when a valid pairing permits it. Pairings can repeat when a draw without repeats is unavailable.

The normal round count is the smallest number of rounds for which **2 to the power of that number** reaches the starting field size, with at least one round. Six or eight starters give three rounds. Nine give four. The event can finish earlier if too few active players remain. A **Swiss bye** gives one recorded win and two tournament points, with no played match or opponent in the tiebreak.

## Calculate league and Swiss standings

1. Count **2 points per recorded match win** and **0 for a loss**. A Swiss bye also gives 2 points. A league bye gives 0.
2. If points are tied, compare **Buchholz**, the sum of the recorded wins of the player's opponents from completed matches with a winner. An opponent who wins two matches contributes **2** to this sum. A bye does not add an opponent.
3. If still tied, fewer losses comes first. If there is still a tie, the earlier position in the original draw order comes first. Some events can apply separate attendance, expulsion or placement rules before displaying final ranks.

| Example Swiss finish | Wins–losses | Tournament points | Buchholz from opponents' wins |
|---|---|---|---|
| A | 3–0 | 6 | 5 |
| E | 2–1 | 4 | 6 = 1 + 2 + 3 |
| B | 2–1 | 4 | 5 = 3 + 1 + 1 |
| G | 2–1 | 4 | 3 = 0 + 2 + 1 |

A ranks first on points. E, B and G have equal points and rank by Buchholz in the order shown. In a full four-player league, if A beats B, B beats C, C beats A and all three beat D, A, B and C each have two wins, one loss and four points. They also share Buchholz **2 + 2 + 0 = 4**. Their original draw order resolves that tie. A standings screen can show only rank, wins and losses, even when it uses these extra values.

In elimination events, read the bracket and any confirmed placements to understand rank. A league or Swiss standings calculator by itself will not reproduce a knockout placement.

## Know when the next pairing is playable

| What you see | What to do |
|---|---|
| **Registered** or **Awaiting approval** | Check the accepted seat, schedule and event-specific approval. A joined roster does not open the match yet. |
| **Preparing tables** or **Waiting for draw** | Check the start, approved roster and any manual pairing. Read **My Dashboard** again when the draw completes. |
| **Scheduled** or **Waiting** | Look for a prior match, start time, round break or next day. The table can be shown before it is playable. |
| **Ready / Play match** | Open the assigned table and take your seat. Finish loading before the countdown ends, then follow the opening roll prompt if required. |
| **Bye** | Check where your next match appears. A confirmed bye uses the rule for the event's format. |
| **Finished** | Read whether you advanced, moved to another bracket, still have a placement match or completed the event. Prize settlement can follow later. |

The first round opens at the scheduled start. With **Together**, later rounds wait for the previous round, any break and the event schedule. If the last match finishes at 18:42 and the break is five minutes, the next round opens at 18:47 at the earliest. Where **When ready** is offered, a pair may start once both players’ preceding matches and required rest are complete, even while other pairings are still playing. The next scheduled day’s start still applies. Round or final match lengths can differ from the default. Read the length shown on your assigned table. For the actual controls, see [match lengths and timing in the setup form](event-settings.md).

**Late registration** applies when offered and can end after a set time or round. An accepted late entrant starts with a first-round assignment and can have to wait for an opponent. If no opponent is found before the window closes, the event can advance that entrant without a played win or loss. Reopen **My Dashboard** to see the outcome. A confirmed bye is different from an unfinished late pairing.

**Attendance** is separate from the move clock. Missing the seat or board deadline can forfeit the match even if you registered. If only one player misses it, the other can advance as the recorded winner. When both miss it, the table can finish with no winner and both can be removed from remaining play. Read the recorded decision for your event, especially in a final or a placement match.

## Qualify through a satellite

When **Information** shows **Satellite qualification**, open the qualifying Sit & Go first. It can have its own variant, capacity, match length and deadline. The qualification rule shows how many players advance. Qualified players receive a place in the main event under its admission conditions. Use **My Dashboard** in the main event to verify your seat after qualifying.

- **Separate fees.** If the qualifying entry is 20 chips and the main entry is 100, you pay 20 to play the qualifier. If you qualify and the main event still shows **Pay now**, pay its 100 chip entry as instructed.
- **Combined fee.** If the card shows a combined entry of 110 chips, you pay it once when joining the qualifier. A player who qualifies and has a confirmed combined entry does not pay again. Qualification and a guaranteed main-event prize are separate.
- Some events allow eligible players to register directly under the rules shown for club eligibility or rating. Check the actual status and amount on the event card.

## Work out the displayed prize

Read **Buy-in**, the currency, club deduction and **Prize plan** in the event. An advertised or estimated amount can change with the number of confirmed entries until the pool is set.

| Example | Calculation |
|---|---|
| Eight confirmed entries at 50 chips each, 10% club deduction | Gross entries **8 × 50 = 400**. Deduction **400 × 10% = 40**. Net pool **360**. |
| Net pool of 360 with 50%, 30% and 20% for ranks 1, 2 and 3 | Rank 1 gets **180**, rank 2 **108** and rank 3 **72**, before any separate adjustments shown for the event. |
| One rate for a rank range | If each of ranks 3 and 4 receives 10%, that range uses **20% in total**. |
| Guaranteed pool of 400, net entries of 360 | If the event goes ahead under this guarantee, the plan pays **400**. When net entries exceed the guarantee, the event's **Distribute surplus** choice determines whether the excess is added. |

When a percentage split leaves fractions smaller than the currency's smallest unit, the leftover units go to the largest fractional shares first. Equal fractional shares favor the higher rank. If the event confirms a shared place, it pools the awards for those places and divides them as evenly as the currency allows. For example, confirmed shared first and second places with awards of 30 and 10 receive **20 each**. Wait for confirmation before treating any absent player's place as shared.

For a scheduled tournament that pays through eighth place, the minimum field must have at least eight players. A maximum, if set, must cover the minimum. Sit & Go uses its own seat and entry settings. For a pending prize, check the event first and then [Wallet](shop-wallet-data.md). For a cancelled event, use the final status and wallet entry to confirm a refund.
