# Dr.odds help for platform super admins

Use this reference for the platform-wide administration menus. Confirm that the person
has platform admin access and identify the correct club, player, product or setting.
Read current limits, requests and balances on the relevant administrative screen.

## Super admin: clubs, players, reviews and game controls

[Full guide and images](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/super-admin.md)

This guide is for platform administrators. For controls inside an individual club, use [Club owner](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/club-owner.md) and [Club team](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/club-team.md).

### Find a Super admin menu

Sign in with a platform administrator account and go to the main platform **Home**. Scroll below the club cards and **Create club** and **Search club** row. The shortcuts here apply to the whole platform or to the club you select within the admin page. From a club's own home page, return to the platform Home to see the full set. **Admin notifications** is also available from the three-line main menu for a platform administrator. Pages with the secondary Super admin navigation also have a **Super admin** tab for the control center.

![Annotated example of the platform Home and the position of its admin shortcuts](https://raw.githubusercontent.com/dr-odds/dr-odds-user-guide/main/media/platform-lobby-en.png)

| Menu | What you can do there |
|---|---|
| **Platform games** | Change official game display names and images, availability, variants, run prices and club overrides. Configure Backgammon bots and post-game analysis. |
| **Payment gateways** | Approve Stripe for the platform and clubs, set the platform diamond rate and manage the platform gateway. [Payment gateway guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/admin-commerce.md) |
| **Shop** | Review and publish products, prices, stock, categories, eligible audiences and downloadable packages. [Platform Shop guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/admin-commerce.md) |
| **Game item studio** | Generate design or sound drafts for supported game items and open them for review in Shop. [Studio guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/admin-commerce.md) |
| **Club owners group chat** | Publish announcements and polls and open the club directory. [Owners group guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/platform-settings.md) |
| **Diamond transfer** | Add or deduct platform diamonds for an account and filter or export the Diamond financial report. [Diamond transfer guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/admin-commerce.md) |
| **Platform settings** | Manage maintenance, club creation, owner group access and visibility of owner and hamburger menus. [Platform settings guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/platform-settings.md) |
| **Site themes** | Preview and apply a site theme. [Themes guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/platform-settings.md) |
| **Loading screen image** | Choose or remove the image shown behind the startup logo and loading bar. [Loading screen guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/platform-settings.md) |
| **Split Club pricing** | Set diamond rates by role for a club split quote. [Split club pricing guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/platform-settings.md) |
| **Admin notifications** | Add or remove email recipients for review alerts. Open pending reviews in **Club management**. |
| **Feature controls** | Control registration and game streaming availability. [Feature controls guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/platform-settings.md) |
| **Club management** | Search clubs, review profile proposals, find members and live games, open licensed-game pricing and review finance. |
| **Player management** | Look up a platform account and inspect account details and each club membership. |
| **Banner** | Manage the Home carousel and open the entry pop-up forms for the login page and platform lobby. [Banner and pop-up guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/platform-settings.md) |
| **Diamond packages** | Set package identifiers, names, diamond amounts, US dollar prices and availability. Find this in the secondary Super admin navigation, for example from **Payment gateways**. [Diamond packages guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/admin-commerce.md) |
| **Owner diamonds** | Check owner diamond balances and confirm verified purchase requests. Find this beside **Diamond packages** in the secondary navigation. [Owner diamonds guide](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/admin-commerce.md) |

### Club management

1. Open **Club management**. Under **Find a club**, enter its name, ID or address. Choose **Search**.
2. Use **Club status** to find **Active**, **Suspended**, **Pending approval** or **Pending deletion** clubs. Switch to **All statuses** to include every status. Use **Previous** and **Next** to move through the results.
3. On the result card, verify the club's public ID and owner's name. The card also shows the status, player count, total game runs and live game count. A pending-review marker identifies a club with an open profile request. Where available, the diamond figure is the owner's platform diamond balance.
4. Open the club. If the pending-review screen appears, follow [Review new clubs and profile changes](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/super-admin.md#review-new-clubs-and-profile-changes). Otherwise the header summarizes players, licensed games, game runs and live games, and you can choose a tab.

| Tab | What the tab shows |
|---|---|
| **Players** | Search by display name, username or email. Filter **Membership status** by Active, Invited or Suspended. The row shows the member's role and total and live game counts for this club. |
| **Live games** | View all supported live games or filter by Backgammon or Roulette. Each card shows the title, format, status and player count or capacity. Where **Enter** appears, it opens the game or event screen. Check its own entry conditions and currently available actions there. **In progress** without an Enter action means the card is informational. |
| **Games** | See the club's licensed games. Each row shows availability and **Platform prices** or **Custom prices**. Open the game to view or change its full pricing schedule for this club. An empty list means no licensed games were returned for the club. |
| **Finance** | Find the club's transaction report, owner chip issuing switch and exclusive chip packages. |

![Annotated Persian example of the club directory](https://raw.githubusercontent.com/dr-odds/dr-odds-user-guide/main/media/club-directory-fa.png)

1. Enter the name, ID or address.
2. Choose a status and submit the search.
3. Verify the club ID on the result card.

#### Filter and export the club financial report

1. Open **Club management → [club] → Finance**. Set **From date** and **To date** for the period. Blank date fields leave that end of the period open.
2. Set **Transaction type** if you are investigating a particular movement. Examples include club credit grants, currency issuance, member transfers, game entries, prizes, club fees, wager holds, settlements and refunds, Slot prize fund movements, Roulette payouts and refunds, Shop purchases, club setup, adjustments and Split Club balance or debt transfers.
3. Set **Report subject** to **Club treasury** or the listed player whose transactions you need. Then choose **All movements**, **Incoming only**, or **Outgoing only**. Incoming and outgoing are relative to the selected subject. For a transfer from the treasury to a player, the same amount is outgoing for the treasury and incoming for that player.
4. Select **Apply filters**. Check **Total incoming**, **Total outgoing** and the transaction count. Each row gives the type, sender and recipient, timestamp and amount. Use the report's own **Previous** and **Next** controls for additional rows.
5. Select **Export Excel** for the result that matches the applied filters. Select **Reset** to clear the filters and start again. Keep files with club member and finance data in your authorized channels.

![Annotated example of the club Finance tab, report filters and Excel export](https://raw.githubusercontent.com/dr-odds/dr-odds-user-guide/main/media/club-finance-report-en.png)

- A **wager hold**, **settlement** and **refund** can be separate movements for one game. Compare their direction and type against the chosen subject.
- **Single game club fees** can appear for the selected player. Read the fee generated, the amount removed from circulation and the amount pending game completion. This summary uses the selected player and the dates independently of the transaction type and direction filters.
- A **copied Split Club history** record is historical context. Use its source club and reference to find the original. Copied history is excluded from current balance totals.

#### Set club chip issuance and exclusive packages

- **Financial settings → Allow owner to issue free chips** controls whether the owner can issue chips directly. Turn off and save to use purchases of club chips with diamonds when an eligible package is available. Check the saved switch for this club before explaining an owner's options.
- **Exclusive chip packages → Add package** opens the form for the selected club. Enter a **2–100 character name**, optionally a **2–1,000 character description**, and positive whole numbers for the **club chip amount** and **diamond price**. Set **Available in this club's Shop** and save. Edit an existing package from its row. **Archive** stops sales. If the first save is unconfirmed and **Retry save** appears, use it to finish that same request.
- An exclusive package is offered to the owner of the selected club and credits their wallet in that club's currency. The [general conversion package](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/admin-commerce.md#general-club-conversion-package) is configured separately in the platform Shop.

### Review new clubs and profile changes

Open **Club management**. For a new club, filter **Pending approval** and check its public ID. For a profile proposal on an existing club, search by the club name or ID and look for the pending-review marker. Open the club card to see its current request. The review link from a notification also opens the club review. **Admin notifications** itself manages the email recipients.

1. Read the club ID, the request type (**New club** or **Profile changes**), submission time and the submitter's account ID.
2. Compare the **Published** and **Proposed** columns for the changed fields. They can include the club name and description, club image, header logo, phone, Instagram, Facebook or X/Twitter. **Not set** means the corresponding value was empty.
3. If useful, write a **Review note** of up to 2,000 characters for the owner. The form says this note is emailed to them.
4. Select **Approve** to publish the requested change or **Reject** to decline it. An unapproved new club is absent from search and cannot admit players. For an existing club, the old approved details stay visible during review, and a rejection leaves those published details in place.
5. If the decision cannot be confirmed or the request was changed elsewhere, select **Refresh request**. Review the latest content and status before acting.

#### Set review email recipients

Open **Admin notifications** from platform Home or the three-line menu. Expand **Email recipients**. Use **Add email** to put one valid address in each row, remove empty or obsolete rows and choose **Save**. The form removes duplicates when saving. If a notification does not arrive, check the saved address and open the request in **Club management**. Email delivery and platform administrator access are separate.

### Player management

1. Open **Player management**. Search by display name, username, email or player ID. Use **Previous** and **Next** if the search spans several pages.
2. On the matching player card, use the details control to expand it. Compare the account ID and email before reporting account information.
3. The account section shows the username, email, player ID, total and live game counts, account creation and last update, platform access, profile visibility, country, profile status and preferred language where provided.
4. Under **Club memberships**, compare active membership count with total memberships. Each row has the club ID, role, membership status, club status, wallet status, verified club-currency balance where present, game and live game counts, join date and last play time. **No wallet** describes a missing or unavailable wallet. An existing wallet can have a zero balance. A recent account update and a recent game are separate dates.

Use this information to locate the correct account and club before handling an authorized request. [Diamond transfer](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/admin-commerce.md#diamond-transfer-and-financial-report) works with platform diamonds. Club currency management is explained under [Club operations](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/club-operations.md).

### Platform games

1. Open **Platform games** and expand a game. **System game name** identifies the installed game. Edit **Club display name**, which appears to players. Set **Game image** by moving and zooming the chosen image inside the square. The optimized image can be up to **300 KB**.
2. Check **Game availability** and **Game types** separately. Turn on the game and each variant clubs should be able to use, then **Save**. The page may still report that live launch is unavailable for an installed game. Existing club licences and club-specific variant and format rules also affect what a player can open.
3. Open **Shop** to configure the price and availability of the licence itself. Use the **Run prices** editor below for diamond fees charged to the club owner when games run. For playable variants, [Backgammon rules](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/backgammon-rules.md) lists all ten Backgammon kinds.

#### Calculate and edit run prices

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

**Example:** An 80-member club follows platform rates and qualifies for the 50-member schedule. Under Tournament, that schedule has an overall price of 20 diamonds, a From 16 Players tier of 30 and a per-game price of 2. With 16 players at first start and seven matches at that same rate, the charges total **30 + 7 × 2 = 44 diamonds**. The organizer's player entry and prize calculations are explained in [Tournament formats](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/tournament-formats.md).

#### Configure Backgammon bots and analysis

Open **Platform games → Backgammon → Bots and analysis**. Each level, **Beginner**, **Intermediate**, **Advanced** and **Grandmaster**, has its own settings.

| Setting | How to read it |
|---|---|
| **Evaluation depth (plies)** | Whole number from 0 to 3. A ply is a half-move in the evaluation. |
| **Best move**, **Near-best move**, **Other eligible move** | Three whole percentages from 0 to 100 that must total exactly 100. They choose between eligible checker moves. For example, 80, 15 and 5 means those are the choice shares, while the result still depends on the board and dice. |
| **Maximum move error (equity)** | A value from 0 to 1 that caps the estimated loss for moves the bot may deliberately choose. Zero permits no intentional error. Cube decisions use the selected depth without deliberate errors. |
| **Post-game analysis depth** | Whole number from 0 to 3. Standard, Nack and Hyper use this analysis depth. Analysis of the other variants follows the Grandmaster depth saved with the game. The form flags differing depths. |

Choose **Save bots and analysis** and look for confirmation. New games use the saved settings. In a conflict or an unconfirmed save, read the message and use **Reload saved settings** only after noting the edits you want to compare, since it discards the draft.

## Super admin: platform settings, appearance and announcements

[Full guide and images](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/platform-settings.md)

These menus require platform administrator access. To find them and confirm whether a setting applies to the site or one club, start with [Super admin navigation](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/super-admin.md).

### Platform settings and menu visibility

Open **Platform settings** from platform Home. **System maintenance** has a separate action at the top. For the remaining sections, change the switches you need, scroll to **Save**, then read the result. If you changed a menu, open the relevant account and club afterward to check its visibility.

![Annotated example of maintenance, club creation, owner chat and owner menu settings](https://raw.githubusercontent.com/dr-odds/dr-odds-user-guide/main/media/platform-settings-en.png)

1. System maintenance status and controls.
2. Club creation switch.
3. Access switch for the club owners group.
4. Owner menu switches. Scroll to see the rest of the form.

| Setting group | What the change does |
|---|---|
| **Club creation** | **Show Create club button** makes the creation flow available. When off, new club creation is unavailable. When on, newly created clubs can still be awaiting review before they appear in search or take members. |
| **Club owners group chat** | **Enable club owners group chat** makes the group available to owners with eligible access. Platform administrators can open it and publish. Ordinary club conversations, union rooms and in-game chat have their own controls. |
| **Club owner menus** | The switches cover Profile, Roles, Permissions, Organization, Invite to Club, Exchange, Diamond Transfer, Games, Slot Machine, club fees, Unions, Ban Player, Entry pop-ups, Background Music, Club Story, Appearance and Settings. Check the correct club role, licence or purchased capability as well as the switch. |
| **Hamburger menus** | The editable rows are Sounds, Notifications, Privacy, Profile, Account settings, Change password, Delete account, Support, Contact us, Rules, Fair Gaming, Random public key, Updates and Log out. If a submenu row is enabled but inaccessible, check whether its parent group is visible. |

#### System maintenance

Open **Platform settings → System maintenance** and read the status. Starting maintenance pauses access and game clocks across the platform. Use the controls only as the authorized maintenance operator during the approved window.

1. While the system is available, enter **Maximum downtime (minutes)** as a whole number from **1 to 1,440**. Choose **Start maintenance**.
2. Wait for the status to move from **Pausing** to **Maintenance is active**. Players see the notice and their remaining game time is preserved.
3. After the system is ready, choose **Finish maintenance**. During **Restoring**, players may see a reconnect message. When the status is available again, confirm normal access and ask affected players to use **Reconnect** when shown.
4. If the action was not confirmed, read the current state. An incomplete pause or restore may offer the retry for that stage. Coordinate with the maintenance operator before doing anything else.

### Feature controls

1. Open **Feature controls**. The cards are **Account registration** and **Game streaming**. Each card has an **Everyone** default.
2. Use **Account registration** to control new email registrations and the creation of new accounts through social sign-in. Existing users can still sign in. The registration card applies to everyone and does not offer club or account exceptions.
3. For **Game streaming**, open **Add or update an exception**. Choose **Club** or **Account**. Enter the exact club name or ID, or the account ID, email or username requested by the form. Choose **Enabled** or **Disabled**, then **Apply exception**.
4. The switches and **Apply exception** save immediately. Review the saved list after each change. Use the switch beside a rule to edit it or the remove control to let the next applicable setting take effect.

Streaming rules apply in this order **Account → Club → Everyone**. For example, when Everyone is off and a club has an Enabled exception, an eligible player in that club can use streaming in supported games. An account-level Disabled rule takes priority for that player. If the button is missing, verify the account, its club, the game and the relevant rule.

### Site themes

1. Open **Site themes** from platform Home. Preview **Dr.odds Classic**, **Noir Gold** and **Christmas · Holly Night** on their theme cards. **Active** identifies the current site theme.
2. In the intended card, choose **Apply to site**. Check for the **Active** badge and reopen Home to verify the result. If saving fails, check the active card again before retrying.
3. The site theme supplies the appearance for general screens and clubs that follow the site. A club with an active club theme keeps it in that club. A player's light, dark or system preference is a separate setting.

### Loading screen image

1. From platform Home, open **Loading screen image** and choose a still **PNG, WebP or JPEG** up to **3 MB** and **4,096 × 4,096 pixels**.
2. Check the **9:16 portrait preview**. Keep important content centered for screens where edges are cropped. Transparent PNG or WebP lets the current theme show through.
3. Choose **Save** and look for confirmation. Open the website or app again to check the next startup. The logo and progress bar are drawn over the image.
4. To restore the theme background, choose **Remove image**, then **Save**. After reopening, check the logo and progress bar over the theme.

![Annotated loading screen editor with choose, preview and save controls](https://raw.githubusercontent.com/dr-odds/dr-odds-user-guide/main/media/loading-screen-editor-en.png)

1. Choose the image.
2. Inspect the portrait preview.
3. Save, then reopen the site or app to confirm the startup appearance.

### Home page banners

Open **Banner → Home page banners**. These images form the carousel near the bottom of platform Home. Settings for this list are saved together.

1. Choose **Add banner** or expand an existing row. Enter separate English and Persian image descriptions, up to **160 characters each**.
2. Select **JPEG, PNG or WebP** up to **12 MB**. Crop to **1472 × 680**. The final image has to fit below **600 KB**. Every row in the list needs its own image, even when its display switch is off.
3. Choose the destination in **On click**.

| Option | What to provide and what opens |
|---|---|
| **Not clickable** | The image rotates in Home without a destination. |
| **Open a menu** | Choose a menu from the list. Examples include Home, Inbox, Wallet, Shop, Data, Friends, Profile, Create club, Search club, Settings, Language, Sounds, Notifications, Privacy and Contact us. |
| **Open a club** | Enter the club ID. The selected club opens when the viewer can access it. |
| **Join a club** | Enter the club ID. The flow leads to membership, including any applicable approval. |
| **Open a tournament** | Enter the club ID and Backgammon tournament ID. The event opens under that club. |
| **Register for a tournament** | Enter the club ID and Backgammon tournament ID. The destination leads to the event registration flow. The player finishes registration there with the usual capacity, access, password and wallet checks. |

4. Turn on the visibility switch for banners you want displayed, set order with the arrows and choose **Save**. Use **Remove banner** and save to remove a row. The editor accepts up to **50** banner rows.
5. Reopen Home as the intended audience and check each visible banner's image, order and destination. If saving highlights a missing field, open the marked banner, correct its image, descriptions or destination, and save again.

### Platform entry pop-ups

From **Banner → Entry pop-ups**, choose **Login page** or **Platform lobby**. These pop-ups overlay the entry page and belong to the platform. For a specific club's entry announcement, use that club's settings instead.

1. Select the location and **Add pop-up**. Each location has its own order. The form supports up to **50 pop-ups** across both locations.
2. **Once** remembers dismissal in the visitor's browser for that login notice or for that platform account's lobby notice. A fresh browser or changed image can show it again. **Every entry** shows the notice on a new visit. Active notices open one at a time in their saved order.
3. Enter the **English image description** and **Persian image description**, up to **160 characters each**. Use a **JPG, PNG or WebP** up to **12 MB**. The editor keeps the image proportions and optimizes it to **600 KB** or less.
4. Enter a full HTTP or HTTPS **Link** only if the image should open a destination. For a login notice, check the destination as someone who has not signed in.
5. Review the display switches and order, then **Save**. Turn off a pop-up to hide it or use **Remove pop-up** to remove its row. Confirm removal for a previously saved row, then save the list.
6. If someone edited the settings while you were working, review your unsaved draft before choosing **Reload latest settings**. Reload replaces unsaved changes for both locations. When checking a Once pop-up, use a fresh browser context or an account that has not dismissed that lobby notice.

### Club owners group chat

1. Check the group access switch in **Platform settings**. For owners, access requires the enabled group and a qualifying active club with the **Club Owners Group Chat** shop item. Administrators can use **Club owners group chat** from platform Home to publish notices.
2. Tap **New post**. Enter message text up to **2,000 characters**, choose one **JPEG, PNG or WebP** image up to **12 MB** and crop it, or use **Add poll**. A post can include any of these.
3. For a poll, enter a question up to **500 characters** and add **2–8 different choices**, up to **200 characters each**. Choose **Publish** and check the new post appears. If submission is unclear, check the feed before creating another post.
4. Members can tap a poll choice to vote and choose another to update it. Tap a reaction to apply it, or tap it again to remove it. The displayed counts summarize votes and reactions. Select **Older posts** to load earlier announcements.
5. Choose **Club list** to search clubs in the group. Expand **Filters** for minimum or maximum player count, number of games or live games. For games played, pick last 7 or 30 days. Sort by name, players, games or live games and select **Apply filters**. Leave limits blank to keep them open and use **Clear filters** to start again.
6. Open a club card to see its public ID, player and game totals, live count, last statistics update and published contacts where listed. When an owner has an eligible destination for **Join**, it opens the union flow for the selected club. Use [Club unions and structure](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/club-community.md) for the steps there.

### Split Club pricing

1. Open **Split Club pricing** from platform Home. The form lists a rate for each supported role.
2. Enter a whole diamond amount of up to **12 digits per member**. **0** means free and a blank field clears the price. Choose **Save** and check the confirmation.
3. A split quote adds the original club roles' rates for the departing member and the selected downline. A blank price blocks the quote only when that role is present. For example, one member at **10 diamonds** and three at **4 diamonds each** cost **22 diamonds** in role charges.
4. Review the quote and the people selected before confirming a split. See [Club community and structure](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/club-community.md) for the owner and member workflow.

## Super admin: platform Shop, diamonds and payment gateways

[Full guide and images](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/admin-commerce.md)

Use these menus with a platform administrator account. [Super admin navigation](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/super-admin.md) shows where to open them. For club-currency controls use [Club operations](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/club-operations.md). For the buyer's experience use [Wallet, Shop and Inventory](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/shop-wallet-data.md).

### Find and edit a platform Shop product

Open **Shop** from platform Home and expand a category. Numbers beside categories and subgroups count their products. Open a card to edit it. The card shows how the product is priced, its diamond amount, the audience and the availability switch. Backgammon cards may also show **2D** or **3D**.

| Category | Where to look |
|---|---|
| **Games** | Game licences, such as the licence a club buys to offer Backgammon. Check the product's price here and its run prices under [Platform games](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/super-admin.md#platform-games). |
| **Platform features** | Club capabilities, payments, streaming, chat, communication and badges. Check the subcategory to find the product. |
| **In-game features** | Game equipment, sounds, analysis or coach items and game communication. Look under the item group. Compatible games restrict the placement of game-specific equipment. |
| **Custom or uncategorized** | Expand the named category or subgroup used for a custom product. The count can help distinguish a collapsed category from an empty one. |

#### Edit the product fields

1. Review **Name** and **Description** with the artwork or sound preview. Name is **2–100 characters** and description **2–1,000**. Existing packaged images and sounds can be updated with a replacement package.
2. Set **Audience** to Players, Clubs or Both when the field is editable. Built-in capabilities and some packaged types have a fixed audience. The audience on the card identifies the intended buyer. To check resale in a club shop, also check the club's own catalogue and permission to buy there.
3. Choose **One-time** or **Monthly** if editable. One-time is a single price. Monthly shows a separate diamond price field and uses recurring billing for eligible items. Some built-in licences, bots, themes, badges and club features have a fixed pricing model.
4. Set **Diamond price** using a whole number. A permitted zero-price item is free. A blank value can leave the item unpriced and unavailable. A club-currency conversion package requires a positive price and amount.
5. Set **Stock** to **Limited** and enter the remaining whole number, or choose **Unlimited**. A limited stock of zero shows that the item is out of stock. Stock and whether a product is published are separate controls.
6. Choose **Category** and **Subcategory**, or add a name if the desired group is missing. For **In-game features**, choose an **Item group** and select **Compatible games**. At least one game is required when the game-specific compatibility list is displayed. The **Communication** group works independently of that list, and owned chat, stickers and voice can be used together where supported.
7. **Save** the product. Check the card and turn on availability when it is ready. If the switch is disabled, check the **Needs price** or **Needs setup** message and the required artwork, package or other fields. Verify how the item looks in the intended buyer's Shop.

#### Add, replace, download or stop selling a product

1. Choose **Add product** and select a template type. The screen offers board, checkers, dice, image set, general product, sticker set and badge templates. Download **Template** and the **Package guide** for the expected contents. Upload a **ZIP up to 24 MB**.
2. When the upload succeeds, the product opens for review. Check the group, thumbnail, equipment image or sound preview. For an item with separate portrait and landscape material, check both. Set its audience, price, stock and availability before expecting buyers to see it.
3. For an existing product, expand it and use **Download package** to retrieve its current package or **Replace package** to upload an updated one. After replacing, review the visuals, compatibility and sale status again.
4. To stop selling an item temporarily, turn its **Availability** switch off. The card goes back to Draft. **Delete** removes the item from the catalogue and asks for confirmation. Earlier purchase records are preserved.

#### General club conversion package

In **Shop → Platform features → Payments**, expand the **general club conversion package**. Enter a positive whole **Club chip amount** and **Diamond price**. Save and enable the product. It is available to eligible owners and goes to the owner's wallet in the buying club's own currency. The owner checks the club and amount before purchasing. Set packages limited to one club from **Club management → [club] → Finance → Exclusive chip packages**. [Exclusive package instructions](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/super-admin.md#set-club-chip-issuance-and-exclusive-packages)

#### Game item studio

1. From Home, open **Game item studio**. Choose a game and one of its available item types. Game and item choices depend on what the Studio supports.
2. Read the displayed guidance and expand the prompt preview if needed. Image types are shown with required dimensions, while sound types show their allowed clip length. Write up to **2,000 characters** in **Describe the design**, for example the materials, contrast, colors or the sound character you want.
3. For artwork, add up to **four JPG, PNG or WebP** references, each up to **12 MB** and **16 megapixels**. Crop or remove an image in its preview. Sound types use a text description. Read the page's note on what goes to the generation provider and submit only material you can use.
4. Choose **Generate shop draft**. While the generation is pending, the page shows its progress. Return to Studio to check the latest request if you leave. If the form reports work already in progress, check that request before submitting another.
5. When the draft is ready, choose **Review in shop**. Check the generated visuals or play the sound samples. Confirm product data, audience, grouping, compatible games, price and stock. Once ready, toggle availability in the Shop. Buyers see a product after it has been listed for sale.

### Diamond packages

From the secondary navigation on an admin page such as **Payment gateways**, open **Diamond packages**. Expand an existing row or choose **Add package**.

1. For a new package choose the **Package key** using lowercase letters and digits, optionally with single hyphens between groups, for example `starter-100`. The existing package key is read-only.
2. Enter the display **Name** and a positive whole **Diamond amount**. In **USD price (cents)**, use a positive number of cents. **1250** means **USD 12.50**.
3. Choose **Draft** while preparing a package, **Active** to offer it in the package flow, or **Retired** to withdraw it. Save, expand the card again if needed and verify the saved state.
4. This package price is for the package flow. The **Price per diamond (USD)** field on **Payment gateways** is a separate rate for automatic Stripe payments.

### Owner diamonds and purchase requests

Open **Owner diamonds** from the secondary admin navigation. In **Club-owner balances**, review the account, its clubs and the account's diamond balance. Open the account name to view the matching profile.

1. In **Purchase requests**, verify the owner or club shown on the request, package, number of diamonds and payment. A request may refer to the owner's personal diamond balance.
2. **Pending** requests can be confirmed after you have matched the payment through the authorized process. Enter the payment reference from the existing payment and choose **Confirm and credit**. The reference field needs at least three characters.
3. **Confirming** indicates a confirmation is being resolved. The reference is held read-only. Check its status before reusing the existing confirmation action. **Paid** shows a confirmed purchase. **Cancelled** indicates that request did not complete.
4. Check the resulting balance and report entry. If the payment is unclear, reconcile the same order before making an adjustment. For an automatic card payment, use its own payment status before following the manual purchase-request flow.

### Diamond transfer and financial report

#### Adjust an account

1. Open **Diamond transfer**. Enter the exact Dr. Odds account ID or email and choose **Find account**. Verify the name, ID and current balance on the result card. The account name opens that person's profile.
2. Choose **Add** or **Deduct**. Enter a positive whole number of diamonds. If the shown balance includes fractions, still enter a whole amount for the adjustment.
3. Check target and direction, then choose **Add diamonds** or **Deduct diamonds**. The change uses the selected account's platform diamond balance. Read the confirmation and compare the updated balance. To locate the outcome later, use the report on the same page.
4. If you receive an error after submitting, check for an existing report row before performing another adjustment. Club wallet transfers are explained in [Club operations](https://github.com/dr-odds/dr-odds-user-guide/blob/main/en/club-operations.md).

#### Filter, interpret and export diamond transactions

Scroll to **Diamond financial report**.

![Annotated diamond report with filters, totals and Excel export](https://raw.githubusercontent.com/dr-odds/dr-odds-user-guide/main/media/diamond-report-en.png)

1. Set the date range. Filter **Account** by name, email, username or ID. Choose a **Category**, **Transaction type** and **Account direction** as needed. Use **Apply filters**. **Reset filters** restores the full selection.
2. Categories include adjustments, game charges, licences, purchases and platform Shop. The narrower transaction types include platform and club diamond transfers, Split Club, diamond purchases, game licence purchases, charges for running games, refunds of game charges and Shop purchases.
3. Check totals for diamonds added, diamonds deducted and game running charges. Each row gives the movement, sender and receiver, amount and date. A game record can also show its mode and club. An administrator adjustment row can identify the authorized account that performed it. Use **Previous** or **Next** for more rows.
4. Choose **Export Excel** to download the applied result. If the report asks to narrow the filters, tighten the period or account and apply again. Keep the file in a private finance or support channel.

**Where is the adjustment?** Look up the exact account in the report, check both directions and set the transaction type to the platform adjustment where useful. If an item moved from the club rather than the platform, use the club transfer type. A game fee and a refund may show as separate records.

### Payment gateways

Open **Payment gateways**. For the platform Stripe form, distinguish **Approve Stripe for the platform and clubs** from **Enable gateway**. Approval permits use of the Stripe option. Enabling the platform gateway makes its own payment flow available once configured. Eligible clubs configure and enable their own gateways separately.

1. Enter **Price per diamond (USD)** with up to two decimal places, from **0.01** to **999999.99**. For example, `0.50` means 50 cents per diamond. The form here takes US dollars. **Diamond packages** uses total price in cents for each package.
2. For a new connection, leave **Enable gateway** off while the authorized payment administrator enters the **Stripe API key** in its designated field and saves to get the **Webhook address**. Use the address shown on the form for the same Stripe account. Enter the corresponding **Webhook signing secret** in its own field. An empty field marked with the saved-secret placeholder keeps the saved value.
3. After the connection has been verified, set approval and enable the gateway as intended, then save. If the secure connection status is pending, have the authorized payment administrator check it before enabling. Use the product's displayed guidance for the setup.
4. The club form uses **Club currency units per USD 1** as a positive whole number. For example, **1,000 club units per USD 1** means one club unit costs **USD 0.001**. The club form offers its own setup guide and automatic or manual connection mode.
5. **Buy diamonds** credits the platform diamond wallet. **Top up wallet** in an eligible club credits that club's wallet. If the club action is missing, check the club's payment capability, platform approval and the club gateway's enabled state.
6. For payment issues, use the payment reference, approximate time and status from the authorized support channel. Confirm the exact payment or refund in the report before adjusting a balance. Keep payment keys and card details out of tickets and chat.
