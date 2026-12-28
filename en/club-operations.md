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

## Manage club inventory and member items

- Open **Club Shop → Club Shop Inventory**. Expand the stock section and open the intended item. Check available copies and which members have received them.
- When resale is allowed, enter the **Sale price** or **Monthly sale price** in this club’s currency and save. Saving the price lists the item. The name, image, description and terms come from the original product. Only eligible products for both clubs and players can be listed. Enter zero for a free price on products that accept it.
- To provide stock directly, choose **Assign to members**, search active members and choose the people you want. A regular assigned copy goes to one member at no cost and works in that club. The selection limit follows available copies. An existing item or access can make a member ineligible. Some badges can be awarded more than once and identify the issuing club.
- **Assigned members** shows current assignments and any period end. Where offered, **Take back** ends the member’s access immediately. A usable copy can return to stock. If the subscription has already ended, there may be no copy to reuse.
- A club-issued monthly item follows the club’s paid period. A member’s shop purchase and an assignment by their club are separate flows.

**Why can’t I set this product’s resale price?** Check whether it is for club use, a badge, a capability, a game license or an item requiring setup. The inventory page explains restrictions. Where assignment is supported, you can still give copies to individual members.

## Owner diamonds and club chips

- **My diamonds** is the platform account wallet. In clubs you own, this owner balance is shared. The club’s chips belong to that club and are used for its own wallet activity or eligible play.
- In versions showing **Owner diamonds**, select an available package and use **Request purchase**. A requested package stays pending until payment is verified. Review **My purchase history** for Pending, Confirming, Paid and credited, or Cancelled. A pending entry is not spendable.
- When owner self-adjustment is enabled, **Club Wallet → Transfer → Adjust my wallet** can increase or reduce the owner’s balance of this club’s currency. Read the action and amount before submitting. The page accepts whole units for these adjustments. Where the platform requires chip purchases for owners instead, use **Buy chips with diamonds** and review the Club Shop package for this club.
- **Diamond Transfer** sends whole diamonds from the current account’s balance to an eligible active member of its downline, subject to permission. Open the menu, select the recipient, enter a positive whole amount and review before submitting. The transfer cannot be reversed from the form. Check success and the wallet history before sending again.

## Set rules for club currency transfers

Open **Club management → Exchange**. This is the settings page. The member area opens from **Wallet** or **Exchange** on the bottom bar.

1. Under **Transfer permissions**, choose allowed directions. **Direct downline only** and **Direct upline only** apply to immediate relationships. **Entire downline branch** and **Entire upline branch** include the reachable people farther along that same direction in the hierarchy.
2. **Everyone to everyone** permits transfers across branches. The form blocks ordinary transfers to yourself. Review the full combination of switches and select **Save**.
3. In the member wallet, check whether a person appears under **Transfer**. Being able to see a direct report’s balance does not guarantee that account is eligible for the transfer. If a search is empty, check the target’s active status and the saved rules.
4. Submit eligible transfers from the sender’s available wallet. If the recipient row and permission explicitly offer an adjustment action, follow the action and amount shown there. Use **History** to confirm the type and direction.

In **History**, filter by date range, direction or person where available. Check the transaction type, From, To, date and transaction ID. If you export Excel, verify the applied filters and preserve the privacy of the balances and people in the report. Copied history from a Split Club remains visible for reference and does not count toward the current balance a second time.

## Accept club wallet payments with Stripe

Use **Club payment gateway** only if it is available, the capability is enabled for the club, and Stripe is approved for club use. Use the Stripe account designated to receive the club’s payments.

1. Open the in-app **Stripe setup guide**. For a test environment use your Stripe sandbox. Check that the account and mode match the values you enter in Dr.odds.
2. Enter a positive whole number in **Club currency units per USD 1**. For example, with 1,000 units per USD 1, the displayed credit for USD 1.50 is 1,500 units. Check the rate and the currency before enabling payments.
3. Enter the Stripe API key only in the gateway field. Use the form’s automatic setup if available and save **Enable gateway**. If it cannot connect automatically, use the in-app **Set up the webhook manually** steps. Keep keys and signing secrets out of chat and screenshots.
4. After setup, eligible members see **Wallet → Buy → Top up wallet**. The form accepts payments from USD 0.50 when the amount converts exactly at the configured rate. It shows the credit before the user chooses **Pay with Stripe**.
5. The money appears in the wallet after payment is confirmed. For a pending payment, check **Recent wallet payments** and choose **Continue payment** if displayed. A failed or expired payment does not credit the wallet. If a payment remains unresolved, ask support to review the payment reference and intended club without sharing card data.

## Enable purchased games and set limits

1. Open **Club management → Games** and expand a purchased game. Use **Game enabled** and select the offered **Available game types** you want to use for new play. An enabled game needs at least one available type. If the screen says live play is unavailable, settings and licenses alone do not open tables.
2. Set the optional **Game name in this club** and **Game card image** so members can identify it. For a custom image, adjust the square crop and review the preview. Save the settings for that game.
3. Check the platform’s running cost and the player stakes separately. When applicable, the platform charges the club owner’s diamonds for a game or round. Members use the club currency for entries and wagers. The game license price is shown in the shop.
4. For Backgammon, review the rules for **Single**, **Sit & Go**, and **Tournament** on the game page. For each displayed format, choose allowed **Free** or **Cash** modes and per-player stakes. A positive minimum requires Cash and becomes the starting stake. A zero minimum allows the enabled modes. Leave the maximum blank to omit a club-specific maximum.
5. Under **Game speed**, set the action time and time bank for the available speed presets. Backgammon action time accepts 1–120 whole seconds and time bank accepts 0–3,600. Zero gives no time bank. Changes apply to new games. Review the separately displayed **Single-game wait time**, from 1 to 86,400 seconds, and whether an unstarted table should stay open while its creator is online.
6. Choose the supported Backgammon opponent mode. When both player and bot are enabled, the single-game creator can choose their opponent. A paid game against a bot uses the designated club funding for the bot’s stack. When **automatic tables (APAC)** is offered, set its separate enable switch, entry modes, stakes and creator permissions. See [Club roles and permissions](club-team.md) for access differences.
7. For Roulette, enable the intended offered type and review the club’s wager maximum. Running Roulette tables use the owner’s diamonds for the configured platform round charge and club currency for player wagers. For other games, configure the fields those game cards provide.

**Why can a member join games but not create one?** Check the game’s enabled types, the specific format’s allowed creation settings, the member’s role or individual permissions, and any minimum cash requirement. If a menu exists only for a version or entitlement they do not have, it cannot be enabled by a player.

## Set the club fee and review the report

Open **Club management → Club fee**. Choose the applicable game. Set the default fee for each format displayed and save. The creation form for an eligible event can provide a different fee. Check the fee shown at creation before opening an event.

If the hierarchy share section is available, choose the first eligible receiving role and review the rate for the next role. A member shares a portion of what they received. For example, 20% of a received share of 100 is 20. An individual override replaces the default for that person. Use **Use role default** to clear it. Some versions save one team share across Backgammon variants and formats. Read the share summary before saving.

In the club finance view, open **Club fee report** when available. Read your own generated fees and navigate down eligible branches. A **Personal**, **Downline**, **Visible total** or **Total on this page** value refers to the scope named next to it. Search affects the current level. Report settings may separately control fees from your own games, direct reports and deeper levels. These scopes apply to Excel exports too. The report measures recorded fees from completed games.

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

## Watch live games with Officer

When the club has **Officer**, the owner or authorized officer opens **Officer → Live games**. Find the game, check the players, type and stake, and select **Watch live**. Players cannot block an authorized Officer observer.

In **Officer settings**, a person allowed to manage the feature can search active members and use **Make officer** or **Remove officer**. Watching games and managing appointments are separate grants. If a user has the menu but cannot see games, check their Officer access, the club’s purchase and whether there is a supported live game.
