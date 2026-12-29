# Data: game history, leaderboards and match analysis

## Find your recorded games

1. From **Home**, select **Data** in the bottom navigation. **Your club statistics** shows the active clubs you can review and a count of your recorded plays across the listed clubs. **Data** inside a club opens that club’s view.
2. Choose the club where you played. The club view shows **Games played in this club** and the count of your recorded plays there.
3. Select the game. You can see different controls and history depending on the game and account. If a game has no recorded plays for you in that club, it may not be listed yet.

![Platform Data showing two sample clubs](../media/platform-data-light-en.png)

1. Total recorded plays across the available clubs.
2. Select a club row to see its game breakdown.
3. **Data** in the bottom navigation.

![Club Data showing two games with recorded plays](../media/club-data-light-en.png)

1. Total recorded plays in the selected club.
2. Open **Backgammon** for its history and available match tools.
3. Open **Roulette** for recent records and settlement amounts.

## Backgammon game history

1. Open the club’s **Data** and choose **Backgammon**, or select **Data** in the club’s Backgammon lobby. Choose the game variant at the top, then expand **Game history** if it is collapsed.
2. Search by a player’s username, a player or match ID, or the game’s session ID. Use the arrows next to the search field to browse pages when they are available.
3. Under **Filter**, choose **Wins** or **Losses**, or limit the list by speed. **Tournaments** includes regular tournament and Sit & Go matches. **Cash games** shows paid singles, and **Rating Games** shows singles with zero entry. Both singles filters also include the corresponding paid or free Single APAC matches. **Free** limits the list to zero-entry matches across formats.
4. Under **Sort by**, choose **Newest**, **Oldest**, **Low Stake** or **High Stake**. If a match is missing, use **Reset**, clear your search, and confirm the variant, club and player account. The ordinary list shows completed matches with a recorded winner. A bracket match finalized without a winner may still have a review available from its own result.
5. Select a match card to see the recorded result and any review controls. You may also be able to open the review directly from the result screen after a match.

### Read the Statistics panel in Game history

| Label | How it is counted |
|---|---|
| **Total Games** | Each recorded match with a winner counts once. The second number is the matches you won. **WIN** is your wins divided by the total, displayed as a whole percentage. |
| **Total Sets** | Each completed hand with a winner counts once. The second number is the hands you won. **WIN** here is the hand win percentage. An older match can lack hand totals, in which case the set values show a dash. |
| **Total score** | Your match win rate as a decimal, rounded to at most two decimal places. Three wins from five matching records give a total score of **0.60** (shown as **0.6**) and a match win ring of **60%**. |
| **best score** and **RANK** | The highest match win rate in the selected club and variant, and your place by match win rate across that same club and variant. Two players with exactly the same rate share a place. If two players are tied first, the next is third. |

Search and game filters change your own totals and win rings. **best score** and **RANK** use the full club and variant standings. For example, a match to 5 can end **5–1** after you win three hands worth 2, 1 and 2 points and the opponent wins one hand for 1 point. That result adds one match win and three wins from four sets to your history. See [Backgammon rules and variants](backgammon-rules.md) for how points are earned on the board.

## Read the Backgammon Leaderboard

Open **Leaderboard** from the club overview or from that club’s Backgammon lobby. This club leaderboard lists players by **NR**, their club rating, in descending order. **XP** shows experience. Equal NR values share a rank, so two players can be first followed by third. The **RANK** in **Game history** uses match win rate and is calculated separately.

| View | How the values are calculated |
|---|---|
| **Last day**, **7 days**, **30 days** | The window contains the selected number of completed days, each measured from midnight to midnight UTC. Results from the current UTC day become eligible once that day closes. Period **NR** starts at 1500 and adds the actual rating gains and losses from that window. Period **XP** adds the experience earned within the window. Choose **All games** or a variant to count activity from the selected games. |
| **All time** | The table shows lifetime club NR and XP through its most recent completed UTC day. Choosing a variant limits the list to players with a qualifying record in that variant. Each listed player still shows the club-wide lifetime NR and XP across all variants. |

For example, if you gained 22.36 NR in one match and lost 6.10 in another during the selected week, your **7 days** NR is **1516.26**. If those were two rated matches to 5 and to 3, your XP for the window is **8**. Check **Last update** in UTC when a completed match has yet to appear. Scroll for more players. If the page tells you the table has updated, select **Try again** to load the current standings.

### How a completed match changes NR and XP

Each player starts in each club with **1500 NR** and **0 XP**. When a completed match with a known target has a winner, the winner gains NR and the loser loses NR. That rule applies to free games, paid singles and tournament matches with eligible results. Both players receive XP equal to the match target. A match to 5 gives each player 5 XP whether it finishes 5–0 or 5–4. A doubles decision or extra points on the final hand affect the match score. The rating calculation uses the winner, the configured target, both players’ prior ratings and each player’s prior XP. A finalized match with no winner adds no NR or XP. A legacy match with no recorded target cannot provide an NR or XP result. In cross-club play, each participant’s rating is credited to the club through which they entered.

To calculate the change in NR for one rated match, use these three steps.

1. Find the square root of the match target, written as `s`. Subtract the loser’s prior NR from the winner’s prior NR to get the rating gap.
2. Compute the base change as `4 × s ÷ (1 + 10^(rating gap × s ÷ 2000))`.
3. For each player, multiply that base change by `max(1, 5 − prior XP ÷ 100)`. Add the result to the winner’s NR and subtract it from the loser’s NR. Round each updated NR to two decimals.

For two players starting at 1500 NR and 0 XP, the first rated match to 5 leaves the winner at **1522.36 NR** and the other player at **1477.64 NR**. Both have **5 XP**. Players with different prior XP can gain and lose different amounts in the same match.

## Review the board and moves

1. Open a recorded match to review it. The header and information area can show the players, match details, scoring, result, and whether the doubling cube was enabled.
2. Open **Movements**. Choose the numbered set or game you want to replay. Expand a move row to see the dice and recorded checker move. Doubling actions can appear as **Doubles**, **Take** or **Pass** when applicable.
3. Select a movement to replay it on the recorded board. If the board has focus, the left and right arrow keys step between moves. Watch the position before and after the replay to see which points changed.
4. If move analysis is available, expand the move to compare the recorded decision with candidate moves. Selecting a candidate can preview it on the board. The recorded result stays the same.
5. **Statistics** can show **Simple** and **Expert** views. In **Expert**, look under **Overall**, **Luck**, **Checker Play** and **Cube Decisions** for the available measures. A dash or unavailable message means a metric was not supplied. Some older records offer replay only.

### Read PR, move quality and ratings

- **PR** measures your decisions in the analyzed match. A lower value means fewer or smaller errors on average. Where this measure is available for **Standard**, **Nack** or **Hyper**, its value is half the absolute overall error rate shown in the review. For example, a recorded error rate of −12 gives a PR of **6**. Other variants can show their own analysis measures. Check the label before comparing results.
- **Unmarked Unforced Moves** is the percentage of decisions with a choice of movement that were graded without a doubtful, bad or very bad mark. If 3 of 20 unforced moves were marked, the figure is **85%**. **Best Unforced Moves** counts decisions where the selected move matched the top choice in the analysis.
- **NR** and **XP**, when shown in a match review, reflect the club rating and experience recorded after that match. The review rounds NR to a whole number. Both values can differ from the latest leaderboard.

### Analysis access and progress

Detailed decision analysis can require **Game Analysis** access from **Shop**. Open the correct offer for your account or club. When detailed analysis is available, it applies to your own decisions and can show up to four candidate moves. Purchasing access does not create a replay for a match whose board or movements were never recorded.

- If you can request analysis, start it from the match or its result. The page may say it is preparing, in the queue, or being analyzed. You can visit another menu and return later.
- If the request failed, use the retry or refresh option shown. The match record can stay available even if the latest analysis status cannot load.
- If a match has an older replay-only report, does not support analysis, or the original report used a different cube setting, review the recorded result and replay if available. Do not interpret absent metrics as a score of zero.

## Export or share a Backgammon match

- Open **Download** in a private match review to see formats allowed for that match. Options can include Excel (.xlsx), match formats (.xg, .mat or .sgf) and XG Position (.xgp). For **XG Position**, select a recorded movement first. The file captures the board just before that set and turn.
- Wait for the download. Your browser or app may ask how to save or share the file. If the current format fails, return to the match and check which choices are offered.
- If you see **Share match publicly**, selecting it makes a public link to the match’s shareable statistics, movements and charts. Review what you want to publish before selecting it. The app can open your device’s share sheet, copy the link or display **Open public match link** if you need to copy it manually. Anyone who receives the public link can open the shareable view while it remains available. Detailed move analysis remains private.
- If a shared link says **This match has not been shared publicly, or the link is invalid**, ask the sender to copy the working public link from the match review.

## Save a video of a Backgammon game

A Backgammon screen that offers a video button can record the game on your device. This is separate from the match record in **Data**.

1. Choose **Record game** and read the **Record this game?** prompt. The recording is silent, but visible game messages and pop-ups can appear in the video.
2. Choose a quality if offered and select **Start recording**. If the browser asks which tab to record, select the one with the game. Allow multiple downloads or choose a folder when prompted if you want to save every hand. On iPhone, allow Dr.odds to add videos to Photos when asked.
3. Use **Stop recording** or finish the game. The app can save one video per hand. If a **Game videos** window opens, save or download the hands you want before closing it. Unsaved videos in that window are discarded.
4. On iOS, check Photos. On Android 10 and later, check the gallery’s Dr. Odds folder. In a browser, look in Downloads or the folder you selected. If recording is unavailable, use a supported browser or an app version that offers the video control.

## Other game histories and rankings

| Game or screen | What to look for |
|---|---|
| **Roulette** | Personal game history shows plays, wins, and recent wager and payout amounts. Read both amounts in the selected club’s currency. A roulette table history can show recent results for that specific table. |
| **Six Dice Fortune / Slot Machine** | The personal view can show **Recent rolls**, **Recent wins**, and your latest 10 rolls in that club. These counters summarize those recent rolls. A recent winners list is a separate view. |
| **Leaderboard** for Roulette and Six Dice Fortune | Where offered, rows are ordered by **Win %** for the selected club and period. Roulette counts settled bets with a positive payout as wins. Six Dice Fortune counts settled rolls marked as wins. The win percentage is wins divided by settled records, and exact ties share a rank. **Daily**, **Weekly** and **Monthly** use UTC calendar periods, with weeks starting on Monday. **All time** includes lifetime records in that club. |

For amounts that were charged or credited, use [Wallet and shop](shop-wallet-data.md). If a recorded result and wallet amount appear inconsistent, tell support the club, game, approximate timestamp and transaction ID from the private record.
