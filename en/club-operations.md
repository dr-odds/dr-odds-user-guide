# Club operations: shop, currency, games and fees

These are club-level controls. Open the correct club and check that you have permission to perform the operation. Individual member wallet and shop instructions are in [Wallet, shop and data](shop-wallet-data.md).

## Buy a game or feature for a club

1. Open the club and choose **Club Shop** in the management buttons. Owner purchases from the platform use the owner’s account diamonds. The selected club receives the entitlement.
2. Open the product card. Check its eligible club or audience, quantity, diamond price, and whether it is one-time or monthly. For a chip package, check the number of club currency units and whether the package applies to your selected club.
3. Add the products and quantities you want. Review the cart total. Select **Buy** when the total, club and renewal terms are correct.
4. Read the result for each item. If only part of the cart was purchased, the remaining items stay selected. Use the displayed **Retry purchase** action to check a purchase that was not confirmed. If the page reports a completed purchase but an unfinished assignment, use **Retry assignment** or check Club Shop Inventory for the copies.
5. Return to the relevant club menu to configure the purchase. A **Purchased for this club** label or an active subscription does not turn on every feature setting.
6. For a monthly purchase, open the item details to check the renewal date and whether auto-renewal is on. **Cancel auto-renewal** stops the next charge. A period already paid for can remain available until its end.

The Club Shop can offer games, club capabilities, bot licenses, chip packages, themes and items for members. Product names, eligibility and stock vary. Some capabilities appear as club settings after purchase. A game purchase applies to one club even when the same owner runs several clubs.

### Buy for this club or hand out copies at checkout

**Platform Catalog** is the owner’s catalog in **Club Shop**. Expand the category and, where available, expand its smaller product group. Use the quantity controls in the product row. Opening a card shows its description, cost, purchase model and eligible preview. For chip packages, the figure next to the diamond icon is the price. The figure next to the club currency icon is the credit per package. **Club-exclusive** means that package is sold for the named club. With two 500-chip packages you receive 1,000 chips, at twice the displayed diamond price.

For a member item or badge with recipient options, set the quantity, choose **Choose recipients**, search the active members and **Save recipients**. Each selection takes one copy. If you buy three copies and choose two people, the third copy goes to club stock. Eligible copies can be assigned later. When a monthly purchase is displayed, review the next renewal and the total for all copies in the product details.

**Why can my shop manager see inventory but not the Platform Catalog?** A non-owner with **Club shop management** opens the club’s existing stock and its permitted price and assignment controls. Buying from the owner’s diamond balance and managing the resulting club subscriptions are Owner actions. If the goal is to buy a member item with club chips, open **Shop** in the bottom bar using the eligible player account.

## Manage club inventory and member items

- Open **Club Shop → Club Shop Inventory**. Expand the stock section and open the intended item. Check available copies and which members have received them.
- When resale is allowed, enter the **Sale price** or **Monthly sale price** in this club’s currency and save. Saving the price lists the item. The name, image, description and terms come from the original product. Only eligible products for both clubs and players can be listed. Enter zero for a free price on products that accept it.
- To provide stock directly, choose **Assign to members**, search active members and choose the people you want. A regular assigned copy goes to one member at no cost and works in that club. The selection limit follows available copies. An existing item or access can make a member ineligible. Some badges can be awarded more than once and identify the issuing club.
- **Assigned members** shows current assignments and any period end. Where offered, **Take back** ends the member’s access immediately. A usable copy can return to stock. If the subscription has already ended, there may be no copy to reuse.
- A club-issued monthly item follows the club’s paid period. A member’s shop purchase and an assignment by their club are separate flows.

**Why can’t I set this product’s resale price?** Check whether it is for club use, a badge, a capability, a game license or an item requiring setup. The inventory page explains restrictions. Where assignment is supported, you can still give copies to individual members.

## Find the club’s financial controls

Use [Club finances, payments and fees](club-finance.md) to set transfer limits and fees, connect Stripe, transfer diamonds, buy or adjust club currency, and export filtered history. The **Wallet** on the bottom bar opens the current club’s wallet. From the main lobby it opens your platform diamond wallet.

## Enable purchased games and set limits

1. Open **Club management → Games** and expand a purchased game. Use **Game enabled** and select the offered **Available game types** you want to use for new play. An enabled game needs at least one available type. If the screen says live play is unavailable, settings and licenses alone do not open tables.
2. Set the optional **Game name in this club** and **Game card image** so members can identify it. For a custom image, adjust the square crop and review the preview. Save the settings for that game.
3. Check the platform’s running cost and the player stakes separately. When applicable, the platform charges the club owner’s diamonds for a game or round. Members use the club currency for entries and wagers. The game license price is shown in the shop.
4. For Backgammon, review the rules for **Single**, **Sit & Go**, and **Tournament** on the game page. For each displayed format, choose allowed **Free** or **Cash** modes and per-player stakes. A positive minimum requires Cash and becomes the starting stake. A zero minimum allows the enabled modes. Leave the maximum blank to omit a club-specific maximum.
5. Under **Game speed**, set the action time and time bank for the available speed presets. Backgammon action time accepts 1–120 whole seconds and time bank accepts 0–3,600. Zero gives no time bank. Changes apply to new games. Review the separately displayed **Single-game wait time**, from 1 to 86,400 seconds, and whether an unstarted table should stay open while its creator is online.
6. Choose the supported Backgammon opponent mode. When both player and bot are enabled, the single-game creator can choose their opponent. A paid game against a bot uses the designated club funding for the bot’s stack. When **automatic tables (APAC)** is offered, set its separate enable switch, entry modes, stakes and creator permissions. See [Club roles and permissions](club-team.md) for access differences.
7. For Roulette, enable the intended offered type and review the club’s wager maximum. Running Roulette tables use the owner’s diamonds for the configured platform round charge and club currency for player wagers. For other games, configure the fields those game cards provide.

**Why can a member join games but not create one?** Check the game’s enabled types, the specific format’s allowed creation settings, the member’s role or individual permissions, and any minimum cash requirement. If a menu exists only for a version or entitlement they do not have, it cannot be enabled by a player.

### What the game settings control

| Field or section | How to use it |
|---|---|
| **Game name in this club** | Enter 2–80 characters. This name helps players find the game card and does not change the game’s rules. |
| **Game card image** | Choose an image and position it inside the square. The saved crop is at most 300 KB. |
| **Game enabled** and **Available game types** | Enable the game and check at least one available type. The ten tested Backgammon rule sets are in [Backgammon rules](backgammon-rules.md). |
| **Opponent type** | For Backgammon, enable player vs player, player vs bot or both as offered. Choose **Bot identities** when available to set the name and round portrait for Beginner, Intermediate, Advanced and Grandmaster. Names are 1–80 characters and crops are at most 300 KB. Identity changes apply to new games. |
| **Single-game wait time** | Enter 1–86,400 seconds. With **Keep the table open while its creator is online** active for an eligible human table, an unstarted table remains available after its wait time only while its creator remains online. |
| **Game speed** | Configure the allowed seconds for an action and the reserve time for **Fast**, **Normal** and **Slow**. The default preset values are 8/60, 10/90 and 15/180 seconds respectively. A club can customize those values. |
| **Settings by format** | For **Single**, **Sit & Go** and **Tournament**, keep at least one available **Free** or **Cash** mode. Set a whole per-player minimum, and set an optional maximum at or above it. Owner role checkboxes appear separately for each format. |
| **Automatic tables (APAC)** | Configure enablement, allowed payment modes, limits and authorized creators separately. The independent Manager can be given this creation format. |
| **Maximum stake** for other games | Enter a club-specific wager maximum when offered. A blank field leaves the club’s field unset. A slot wager has its own settings page. |

**Example.** To let an event organizer create paid Sit & Go with 50–250 chips per player, open the **Sit & Go** settings, enable **Cash** and enter 50 and 250. Grant that role the corresponding creation permission. A member can still join an eligible event even when they cannot create one. To create the specific event or table, see [all fields in the creation forms](event-settings.md). This club’s settings govern which fields, variants and limits the creator can select.

**Where do I change the default fee?** Open **Club fee**, which is separate from game enablement and the stake limits above. Each format has its own fee. See [set fees and report access](club-finance.md).

## Configure Slot Machine and its prize fund

Open **Club management → Slot Machine** if the club has access.

![Earlier example of the Slot Machine settings in Persian](../media/slot-settings-fa.png)

The image highlights the enable and banner controls (1), wager mode (2) and range inputs (3). Callout 4 is an older prize panel. Use the fund controls listed below if your screen has replaced it.

1. Review the current enable switch and prize fund.
2. Choose the lobby banner. The crop is 3:1, using JPEG, PNG or WebP. The output is limited to 500 KB. The banner is required before enabling play.
3. Under **Player wager**, choose **Fixed wager** for one amount or **Player chooses** to set a positive minimum and optional maximum. A maximum must be at least the minimum.
4. Review **Club fee (%)** and **Winning multipliers**. The fee is 0–100% with up to two decimal places. The balance of each wager goes to the fund. Multipliers are non-negative whole numbers. A zero multiplier hides that row from the player guide. Only the first matching combination pays. Six 6s has its own jackpot rule.
5. Review **Golden Wild**, which is off by default. Its description in the form explains the optional rule and how the changed die is marked. Save the game settings and check whether the game is enabled.
6. The club owner can use **Add or withdraw funds → Transfer funds**. Enter a positive amount to move club currency from the owner’s club wallet to the fund, or a negative amount to withdraw available funds. Save the initial settings to create the fund if the transfer form is disabled.
7. If you choose **Scheduled fund top-ups**, set the interval, amount and optional ceiling. The ceiling affects scheduled top-ups only. A player wager or manual deposit can take the fund above it. Scheduled transfers run while Slot Machine is enabled. If the wallet cannot cover the next transfer, unfunded intervals are skipped.

![Example of the interval, transfer amount and optional ceiling](../media/slot-scheduled-funding-en.png)

This example shows where to set the interval and club currency per transfer, check the optional ceiling and save. Use the values appropriate for your club.

**Why are new rolls blocked even after the last prize was paid?** Prizes are settled in full. If a prize leaves the fund negative, the game pauses. Add funds as needed, explicitly enable Slot Machine, save and review the status. Adding funds alone does not resume play.

## Set up Backgammon bots

Open **Club backgammon bots** after purchasing bots for this club. Choose a bot and review its **Active** switch, name and playing level. Bot accounts have a **BOT** label when shown.

- For **Single games**, choose automatic table creation and/or joining existing tables. Select eligible players, bots or both according to the form. You can limit allowed bots to a named list. If two bots are selected as opponents, both must allow each other. Check game type, length, stake, time, cube and other offered rules.
- Under **Working hours**, choose a time zone, days and hours. Equal start and end times represent a whole day. An overnight interval uses its start day. Optional active dates limit the schedule. Games already in progress can finish after working hours.
- If your release offers automatic scheduled tournament registration, set **Registration rules** and a maximum enrollment count. Use the format limits the form lists. The rules exclude private events and Sit & Go. If that section is absent, there is no tournament schedule to configure there.
- For paid play, use **Allocate budget** to move club currency into the bot’s wallet. Winnings enter that wallet and the club can return available unused budget. There is no automatic refill.
- If shown, **Club activity rate** sets the shared pace of new tables. Zero pauses creation and each bot’s waiting-table limits still apply. **Apply these settings to all bots** copies behavior, schedules and rules while keeping each name and wallet balance.
- Pausing a bot cancels its waiting tables. Games and paid event entries already committed continue according to their rules.

### Control when and how bots play

| Setting | What changes when you save |
|---|---|
| **Play with each other** | Enables both creating and joining tables with other club bots. It starts with a one-waiting-table limit. To restrict opponents, choose specific bots on both sides. |
| **Create tables and wait for players** | Enables bot-created tables for players and switches off joining an existing table. |
| **Custom permissions** | Set Create, Join and the allowed opponent types yourself. An empty specific-bots list allows every eligible club bot. |
| **Minimum create interval** and **Close waiting table after** | Enter 0–1,440 minutes for each. Zero means no additional create delay or no waiting limit respectively. **Maximum waiting tables** is 1–20. |
| **Table stake / maximum join stake** | Sets the bot-created stake and the largest stake the bot may accept when joining. Review the bot’s budget and club payment and stake settings. |
| **Rules at a Single table** | Choose the variant, match length from 1, 3, 5, 7, 9, 11, 13 or 15 points, and speed. Depending on the variant, choose doubling cube. Choose a preferred color and the higher or lower opening die. |
| **Scheduled tournaments** | With registration enabled, an event must match at least one enabled rule. Use a name pattern, optional scheduled start window and maximum entry fee. The UI allows up to 20 rules and 1–20 concurrent registrations. In a name pattern, `*` matches any text and `?` matches one character. |
| **Use the shared club rate** | Set 0–60 new tables per minute for all club bots together and **Save club rate**. Individual waiting table and timing limits still apply. |
| **Copy or apply settings** | Copy behavior from a selected bot and review before saving, or apply the chosen bot’s behavior to all purchased bots. Bot names and balances stay individual. |

A bot can join one table at a time. While enrolled in a scheduled tournament, it does not create or join new Single games. If a bot remains idle, check its **Active** setting, local weekday and hours, optional activity dates, opponent permissions, allowed variant, shared rate and available balance. For an overnight schedule from Monday 22:00 to Tuesday 02:00, select Monday as the start day.

## Watch live games with Officer

When the club has **Officer**, the owner or authorized officer opens **Officer → Live games**. Find the game, check the players, type and stake, and select **Watch live**. Players cannot block an authorized Officer observer.

In **Officer settings**, a person allowed to manage the feature can search active members and use **Make officer** or **Remove officer**. Watching games and managing appointments are separate grants. If a user has the menu but cannot see games, check their Officer access, the club’s purchase and whether there is a supported live game.
