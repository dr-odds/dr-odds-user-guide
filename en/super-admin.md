# Super admin: clubs, players, reviews and game controls

This guide is for platform administrators. For controls inside an individual club, use [Club owner](club-owner.md) and [Club team](club-team.md).

## Find a Super admin menu

Sign in with a platform administrator account and go to the main platform **Home**. Scroll below the club cards and **Create club** and **Search club** row. The shortcuts here apply to the whole platform or to the club you select within the admin page. From a club's own home page, return to the platform Home to see the full set. **Admin notifications** is also available from the three-line main menu for a platform administrator. Pages with the secondary Super admin navigation also have a **Super admin** tab for the control center.

![Annotated example of the platform Home and the position of its admin shortcuts](../media/platform-lobby-en.png)

| Menu | What you can do there |
|---|---|
| **Platform games** | Change official game display names and images, availability, variants, run prices and club overrides. Configure Backgammon bots and post-game analysis. |
| **Payment gateways** | Approve Stripe for the platform and clubs, set the platform diamond rate and manage the platform gateway. [Payment gateway guide](admin-commerce.md) |
| **Shop** | Review and publish products, prices, stock, categories, eligible audiences and downloadable packages. [Platform Shop guide](admin-commerce.md) |
| **Game item studio** | Generate design or sound drafts for supported game items and open them for review in Shop. [Studio guide](admin-commerce.md) |
| **Club owners group chat** | Publish announcements and polls and open the club directory. [Owners group guide](platform-settings.md) |
| **Diamond transfer** | Add or deduct platform diamonds for an account and filter or export the Diamond financial report. [Diamond transfer guide](admin-commerce.md) |
| **Platform settings** | Manage maintenance, club creation, owner group access and visibility of owner and hamburger menus. [Platform settings guide](platform-settings.md) |
| **Site themes** | Preview and apply a site theme. [Themes guide](platform-settings.md) |
| **Loading screen image** | Choose or remove the image shown behind the startup logo and loading bar. [Loading screen guide](platform-settings.md) |
| **Split Club pricing** | Set diamond rates by role for a club split quote. [Split club pricing guide](platform-settings.md) |
| **Admin notifications** | Add or remove email recipients for review alerts. Open pending reviews in **Club management**. |
| **Feature controls** | Control registration and game streaming availability. [Feature controls guide](platform-settings.md) |
| **Club management** | Search clubs, review profile proposals, find members and live games, open licensed-game pricing and review finance. |
| **Player management** | Look up a platform account and inspect account details and each club membership. |
| **Banner** | Manage the Home carousel and open the entry pop-up forms for the login page and platform lobby. [Banner and pop-up guide](platform-settings.md) |
| **Diamond packages** | Set package identifiers, names, diamond amounts, US dollar prices and availability. Find this in the secondary Super admin navigation, for example from **Payment gateways**. [Diamond packages guide](admin-commerce.md) |
| **Owner diamonds** | Check owner diamond balances and confirm verified purchase requests. Find this beside **Diamond packages** in the secondary navigation. [Owner diamonds guide](admin-commerce.md) |

## Club management

1. Open **Club management**. Under **Find a club**, enter its name, ID or address. Choose **Search**.
2. Use **Club status** to find **Active**, **Suspended**, **Pending approval** or **Pending deletion** clubs. Switch to **All statuses** to include every status. Use **Previous** and **Next** to move through the results.
3. On the result card, verify the club's public ID and owner's name. The card also shows the status, player count, total game runs and live game count. A pending-review marker identifies a club with an open profile request. Where available, the diamond figure is the owner's platform diamond balance.
4. Open the club. If the pending-review screen appears, follow [Review new clubs and profile changes](#review-new-clubs-and-profile-changes). Otherwise the header summarizes players, licensed games, game runs and live games, and you can choose a tab.

| Tab | What the tab shows |
|---|---|
| **Players** | Search by display name, username or email. Filter **Membership status** by Active, Invited or Suspended. The row shows the member's role and total and live game counts for this club. |
| **Live games** | View all supported live games or filter by Backgammon or Roulette. Each card shows the title, format, status and player count or capacity. Where **Enter** appears, it opens the game or event screen. Check its own entry conditions and currently available actions there. **In progress** without an Enter action means the card is informational. |
| **Games** | See the club's licensed games. Each row shows availability and **Platform prices** or **Custom prices**. Open the game to view or change its full pricing schedule for this club. An empty list means no licensed games were returned for the club. |
| **Finance** | Find the club's transaction report, owner chip issuing switch and exclusive chip packages. |

![Annotated Persian example of the club directory](../media/club-directory-fa.png)

1. Enter the name, ID or address.
2. Choose a status and submit the search.
3. Verify the club ID on the result card.

### Filter and export the club financial report

1. Open **Club management → [club] → Finance**. Set **From date** and **To date** for the period. Blank date fields leave that end of the period open.
2. Set **Transaction type** if you are investigating a particular movement. Examples include club credit grants, currency issuance, member transfers, game entries, prizes, club fees, wager holds, settlements and refunds, Slot prize fund movements, Roulette payouts and refunds, Shop purchases, club setup, adjustments and Split Club balance or debt transfers.
3. Set **Report subject** to **Club treasury** or the listed player whose transactions you need. Then choose **All movements**, **Incoming only**, or **Outgoing only**. Incoming and outgoing are relative to the selected subject. For a transfer from the treasury to a player, the same amount is outgoing for the treasury and incoming for that player.
4. Select **Apply filters**. Check **Total incoming**, **Total outgoing** and the transaction count. Each row gives the type, sender and recipient, timestamp and amount. Use the report's own **Previous** and **Next** controls for additional rows.
5. Select **Export Excel** for the result that matches the applied filters. Select **Reset** to clear the filters and start again. Keep files with club member and finance data in your authorized channels.

![Annotated example of the club Finance tab, report filters and Excel export](../media/club-finance-report-en.png)

- A **wager hold**, **settlement** and **refund** can be separate movements for one game. Compare their direction and type against the chosen subject.
- **Single game club fees** can appear for the selected player. Read the fee generated, the amount removed from circulation and the amount pending game completion. This summary uses the selected player and the dates independently of the transaction type and direction filters.
- A **copied Split Club history** record is historical context. Use its source club and reference to find the original. Copied history is excluded from current balance totals.

### Set club chip issuance and exclusive packages

- **Financial settings → Allow owner to issue free chips** controls whether the owner can issue chips directly. Turn off and save to use purchases of club chips with diamonds when an eligible package is available. Check the saved switch for this club before explaining an owner's options.
- **Exclusive chip packages → Add package** opens the form for the selected club. Enter a **2–100 character name**, optionally a **2–1,000 character description**, and positive whole numbers for the **club chip amount** and **diamond price**. Set **Available in this club's Shop** and save. Edit an existing package from its row. **Archive** stops sales. If the first save is unconfirmed and **Retry save** appears, use it to finish that same request.
- An exclusive package is offered to the owner of the selected club and credits their wallet in that club's currency. The [general conversion package](admin-commerce.md#general-club-conversion-package) is configured separately in the platform Shop.

## Review new clubs and profile changes

Open **Club management**. For a new club, filter **Pending approval** and check its public ID. For a profile proposal on an existing club, search by the club name or ID and look for the pending-review marker. Open the club card to see its current request. The review link from a notification also opens the club review. **Admin notifications** itself manages the email recipients.

1. Read the club ID, the request type (**New club** or **Profile changes**), submission time and the submitter's account ID.
2. Compare the **Published** and **Proposed** columns for the changed fields. They can include the club name and description, club image, header logo, phone, Instagram, Facebook or X/Twitter. **Not set** means the corresponding value was empty.
3. If useful, write a **Review note** of up to 2,000 characters for the owner. The form says this note is emailed to them.
4. Select **Approve** to publish the requested change or **Reject** to decline it. An unapproved new club is absent from search and cannot admit players. For an existing club, the old approved details stay visible during review, and a rejection leaves those published details in place.
5. If the decision cannot be confirmed or the request was changed elsewhere, select **Refresh request**. Review the latest content and status before acting.

### Set review email recipients

Open **Admin notifications** from platform Home or the three-line menu. Expand **Email recipients**. Use **Add email** to put one valid address in each row, remove empty or obsolete rows and choose **Save**. The form removes duplicates when saving. If a notification does not arrive, check the saved address and open the request in **Club management**. Email delivery and platform administrator access are separate.

## Player management

1. Open **Player management**. Search by display name, username, email or player ID. Use **Previous** and **Next** if the search spans several pages.
2. On the matching player card, use the details control to expand it. Compare the account ID and email before reporting account information.
3. The account section shows the username, email, player ID, total and live game counts, account creation and last update, platform access, profile visibility, country, profile status and preferred language where provided.
4. Under **Club memberships**, compare active membership count with total memberships. Each row has the club ID, role, membership status, club status, wallet status, verified club-currency balance where present, game and live game counts, join date and last play time. **No wallet** describes a missing or unavailable wallet. An existing wallet can have a zero balance. A recent account update and a recent game are separate dates.

Use this information to locate the correct account and club before handling an authorized request. [Diamond transfer](admin-commerce.md#diamond-transfer-and-financial-report) works with platform diamonds. Club currency management is explained under [Club operations](club-operations.md).

## Platform games

1. Open **Platform games** and expand a game. **System game name** identifies the installed game. Edit **Club display name**, which appears to players. Set **Game image** by moving and zooming the chosen image inside the square. The optimized image can be up to **300 KB**.
2. Check **Game availability** and **Game types** separately. Turn on the game and each variant clubs should be able to use, then **Save**. The page may still report that live launch is unavailable for an installed game. Existing club licences and club-specific variant and format rules also affect what a player can open.
3. Open **Shop** to configure the price and availability of the licence itself. Use the **Run prices** editor below for diamond fees charged to the club owner when games run. For playable variants, [Backgammon rules](backgammon-rules.md) lists all ten Backgammon kinds.

### Calculate and edit run prices

| Field | When the charge applies |
|---|---|
| **Single** | Price in diamonds for a new single game. |
| **Sit-and-Go → Overall** | One event-wide price at first start, after applying the relevant player tier. |
| **Sit-and-Go → Per game** | Price for each match started within the Sit & Go. |
| **Tournament → Overall** | One event-wide price at first start, after applying the relevant player tier. |
| **Tournament → Per game** | Price for each match started within the tournament. |

1. Enter positive whole-diamond prices, up to 18 digits each. An event's player entry amount is configured in club currency by the organizer on the event form.
2. Expand **Club member tiers** to add complete schedules for clubs of different sizes. Use whole thresholds from **1–1,000,000**. The highest threshold the active human member count reaches replaces the full base schedule. The owner, bots and invited or suspended members are excluded. If none qualify, the base schedule applies.
3. In that schedule, expand **Player tiers** under Sit-and-Go or Tournament. Use whole thresholds from **2–1,000,000**. The highest threshold the actual participant count reaches at first start replaces that format's **Overall** value. Late entrants do not recalculate that first charge. Each threshold is unique within its own group, and each group supports up to 50 tiers. Save the game after editing.
4. For a club exception, use **Club-specific prices** and find the licensed club by name or ID. The card lists its active member count and current pricing source. Turn on **Use custom prices**, enter the complete replacement schedule and save. Turn the switch off and save to restore the platform schedule. **Club management → [club] → Games → [game]** opens the same editor.
5. New match starts use the price applicable at that start. Once the event has first started, its overall event charge is fixed. Check the **Diamond financial report** for the recorded charges and refunds.

**Example:** An 80-member club follows platform rates and qualifies for the 50-member schedule. Under Tournament, that schedule has an overall price of 20 diamonds, a From 16 Players tier of 30 and a per-game price of 2. With 16 players at first start and seven matches at that same rate, the charges total **30 + 7 × 2 = 44 diamonds**. The organizer's player entry and prize calculations are explained in [Tournament formats](tournament-formats.md).

### Configure Backgammon bots and analysis

Open **Platform games → Backgammon → Bots and analysis**. Each level, **Beginner**, **Intermediate**, **Advanced** and **Grandmaster**, has its own settings.

| Setting | How to read it |
|---|---|
| **Evaluation depth (plies)** | Whole number from 0 to 3. A ply is a half-move in the evaluation. |
| **Best move**, **Near-best move**, **Other eligible move** | Three whole percentages from 0 to 100 that must total exactly 100. They choose between eligible checker moves. For example, 80, 15 and 5 means those are the choice shares, while the result still depends on the board and dice. |
| **Maximum move error (equity)** | A value from 0 to 1 that caps the estimated loss for moves the bot may deliberately choose. Zero permits no intentional error. Cube decisions use the selected depth without deliberate errors. |
| **Post-game analysis depth** | Whole number from 0 to 3. Standard, Nack and Hyper use this analysis depth. Analysis of the other variants follows the Grandmaster depth saved with the game. The form flags differing depths. |

Choose **Save bots and analysis** and look for confirmation. New games use the saved settings. In a conflict or an unconfirmed save, read the message and use **Reload saved settings** only after noting the edits you want to compare, since it discards the draft.
