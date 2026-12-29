# Club finances, payments and fees

Start in the intended club. Club currency, your platform diamonds and the club’s game-run charges can all appear near one another. Check the icon and name beside an amount before transferring, buying, or setting a fee.

| What you want to do | Where to look | What the amount means |
|---|---|---|
| Check or use club chips | **Wallet** in the club’s bottom bar | The balance of the selected account in this club’s currency. |
| Buy diamonds or check their history | **Wallet** from the main lobby | Your account’s platform diamond balance, shared across the clubs you own. |
| Buy a game, capability, or club chip package | **Club home → Club Shop** | The selected club receives the game or item. The purchaser’s diamonds pay for eligible products. |
| Let members top up their club wallets | **Club home → Club payment gateway** | The owner sets the number of club currency units credited for each dollar of the payment. |
| Change the game fee | **Club home → Club fee** | The club’s default percentage for the selected game and format. |
| Pay an in-game entry or wager | The game’s confirmation or event registration | The currency and cost are shown at entry. Owner charges for platform operation are shown separately when applicable. |

## Set the club’s transfer rules

Open **Club home → Exchange** and find **Transfer permissions**. This is the club-wide rule editor. The **Wallet** shortcut is where people use those rules.

| Rule | Which active members can receive from the sender |
|---|---|
| **Direct downline only** | Members directly below the sender. |
| **Direct upline only** | The one member immediately above the sender, when one exists. |
| **Entire downline branch** | Direct reports and every reachable level below them in the same branch. |
| **Entire upline branch** | The immediate upline and the people further up the same chain. |
| **Everyone to everyone** | Eligible active members across branches. Ordinary self-transfers remain unavailable. |

The branch rules can be used together. For example, in the hierarchy Owner → Sara → Arman → Mina, with **Direct downline only** active, Sara can send to Arman. With **Entire downline branch** active, Sara can also send to Mina. A member in another branch appears only if permitted by the saved rules. All branch switches off with **Everyone to everyone** off leaves no ordinary recipients. Select **Save** and check that the intended recipient list appears in the club wallet.

## Transfer chips or adjust a direct report’s wallet

1. Open **Wallet → Transfer** in the selected club, then check **My Coins** and the club symbol.
2. Use **Search Member** to find an eligible recipient by display name or role. The list is paginated. Check the recipient’s role in case similar names appear. **Direct downline balances** can show a person who is outside the current transfer rules.
3. For ordinary transfers, enter a positive whole number and select **Send Out**. The amount comes out of your current wallet. For a permitted direct report with adjustment buttons, choose **Add funds** to send the amount or **Deduct funds** to move it from that member’s wallet back to yours. Select **Apply adjustment** after checking the direction. Paying a different member and adjusting an eligible direct report are shown as different actions in the form.
4. Wait for the confirmation and check the two balances if visible. If you leave before seeing confirmation, use **History** to check the result before sending again. In an ordinary transfer or direct-report deduction, the wallet paying the amount needs enough available currency.
5. If the person is missing, check they belong to this club, their membership and wallet are active, and the relationship is permitted. Moving a member in **Organization** can change which transfers qualify.

If the owner’s wallet policy allows it, **Wallet → Transfer → Adjust my wallet** presents the owner’s own row. Select **Add funds** or **Deduct funds** and enter a whole amount. If owner self-adjustment is disabled, select **Buy chips with diamonds** to open the Club Shop of this club. Confirm the chip quantity, diamond price and destination club before purchasing.

### Find or export a club wallet record

Open **Wallet → History** and choose dates, **Direction** (all, Given, or Received) and **Person** as available. The beginning date must be on or before the ending date. Expand a record to check **Transaction type**, **From**, **To**, **Date and time** and **Transaction ID**. Use **Export Excel** to download the visible scope with the applied filters. A record marked as copied from a split shows its originating club and transaction reference. The copy is for reference and does not change the current balance.

## Transfer diamonds to an eligible member

Open **Club home → Diamond Transfer** with the relevant permission. You can also check eligible clubs from **Wallet → Transfer** at platform level.

1. Verify the **Personal diamond balance** and intended club. Search the eligible active members in your downline. A club chip transfer and a diamond transfer use different balances.
2. Select the right member and enter a positive whole number of diamonds. Confirm the recipient and amount shown. The form cannot reverse a completed transfer.
3. When the action succeeds, compare the current diamond balance with **Wallet → History** at platform level. If a member is unavailable, check the club, permission, active downline eligibility and wallet status.

**Where do I see diamonds I bought?** Open **Wallet** in the main lobby and select **History**. Platform wallet payments, diamond transactions and any package purchase records are listed separately. A payment in progress will not be reflected in your spendable balance until confirmed. If a club shows an **Owner diamonds** balance page, it shows the same owner account balance for club purchases and charges.

## Enable and check club wallet payments

The club payment capability and platform availability determine whether **Club payment gateway** and member **Wallet → Buy** appear.

1. Open **Club home → Club payment gateway** and the built-in **Stripe setup guide**. Follow the guide for the club’s own Stripe account. Use matching Stripe test values for an authorized test club.
2. Enter a positive whole number in **Club currency units per USD 1**. At 1,000 units per USD 1, USD 1.50 credits 1,500 units. The wallet shows the conversion before checkout. The earliest accepted amount is USD 0.50 and the amount must convert exactly into representable club currency.
3. Follow the in-app setup instructions and save **Enable gateway**. If automatic setup is not available, follow **Set up the webhook manually** on that screen. Keep the Stripe credentials private.
4. With an eligible member account, open **Wallet → Buy → Top up wallet**. Enter the amount, check the club and the credit, then use **Pay with Stripe**. Review **Recent wallet payments** afterward. **Continue payment** reopens an eligible pending payment. A failed or expired payment does not credit the wallet.
5. If a payment remains unresolved, share the payment reference, club and approximate date through support. Keep account secrets and card details private.

## Set fees for Single, Sit & Go and Tournament

Open **Club home → Club fee**. Expand the intended game under **Club fees by game**. Enter a whole percentage from 0 to 100 in each field and **Save**. **Single**, **Sit & Go** and **Tournament** have independent defaults. An eligible event creator can change the displayed default in a new Sit & Go or tournament. Check the final fee on the event or table, particularly for earlier events and games.

**Example.** Two players pay 50 chips each at an ordinary club Single Backgammon table. The entry pool is 100 chips. A 10% fee is 10 chips and the remaining prize is 90 chips. At 0%, the full 100 chips are available as the prize. The result for other formats can depend on event rules, guaranteed prizes or union settlement. See [prize and entry calculations](tournament-formats.md).

### Decide who can see fees from each level

The Owner can open **Club fee → Club fee report access**. In **Role access**, expand the role and select the required scopes. Each checkbox works independently.

- **Club fees from own games** covers the member’s personal recorded fees.
- **Club fees from direct reports** covers people directly below that member.
- **Club fees from all lower levels** covers deeper levels in the member’s own branch.

Select **Save** in the role’s section. To make a different choice for one person, select them under **Individual access** and save the complete list for that person. The saved individual setting replaces all three role scopes. Select **Use role default** to restore the role’s choices. The owner’s access is fixed and the same visibility limits apply to Excel exports.

If your release presents the **Club fee report**, expand a member with visible direct reports to follow the branch. The labels **Personal**, **Downline**, **Visible total** and **Total on this page** describe the scope of each amount. Searching refines the current level. **My team** returns to the top of your report. For a support request, include the club and selected scope rather than sharing anyone else’s transaction details.
