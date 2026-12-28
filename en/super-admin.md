# Super admin: clubs, players and game pricing

**Audience:** Platform super admins. Club owners and club managers use [Club owner](club-owner.md) and [Club team](club-team.md) instead.

Open **Super admin** from the platform lobby. Some shortcuts sit directly on Home, and others are reached through **Platform settings**, **Banner**, or a game or club detail page. Check the selected club and account before saving. Admin controls, particularly global availability and pricing, can affect more than one club.

![Older example of Home showing club selection and platform admin shortcuts](../media/platform-lobby-en.png)

1. Club selection provides context for club actions.
2. Use Search for a club or Create club when available.
3. Platform shortcuts open separate admin pages. The current layout and shortcut list can vary.

| Task | Where to start |
|---|---|
| Review a club or see its players, live games, running costs and transactions | **Club management** → select the club |
| Review a new club or a proposed club profile change | **Admin notifications** → **Pending reviews**, or open the pending club in **Club management** when its review is offered |
| Look up a platform player | **Player management** |
| Configure game availability and costs | **Platform games** |
| Manage products, diamond packages and payment options | [Platform shop, diamonds and payment controls](admin-commerce.md) |
| Manage features, presentation and announcements | [Platform settings and announcements](platform-settings.md) |

## Club management

1. Open **Club management**. Under **Find a club**, search by club name, ID or address and choose **Search**.
2. Use **Club status** to find Active, Suspended, Pending approval or Pending deletion clubs. Clear the filter if you know the club exists but it doesn't appear.
3. Check the displayed club ID before opening the result. Similar names can identify distinct clubs.
4. Choose the relevant tab:

| Tab | What it shows and how to use it |
|---|---|
| **Players** | Search that club’s members. Use **Membership status** to narrow to active, invited or suspended members. Review the actual game counts beside the membership. |
| **Live games** | Filter by game. Check the format, current status and capacity. **Enter**, when available, follows the usual game entry, membership and wallet rules. A match already in progress may be viewable rather than joinable. |
| **Games** | Open a game already licensed to the club to review its running-cost schedule. This tab may be absent in older versions. |
| **Finance** | Review transactions or change financial settings when those panels are available. Use the date range, transaction type, report subject and direction before comparing totals. |

![Persian example of the club directory with search, filters and club cards marked](../media/club-directory-fa.png)

1. Enter the club name, ID or address. 2. Narrow the status and choose Search. 3. Check the club ID and open its result.

### Export the club financial report

1. Open **Club management → [club] → Finance**.
2. Select **From date** and **To date** for the period you are checking.
3. Set **Transaction type** (such as member transfer, game entry, prize or slot fund movement) and **Report subject** (such as club treasury or a specific member when listed).
4. Choose **All movements**, **Incoming only**, or **Outgoing only**. Direction is relative to the chosen subject.
5. Select **Apply filters** and compare **Total incoming**, **Total outgoing**, and the transaction count.
6. Select **Export Excel** to export the matching result. **Reset** clears the filters. For a player, a separate single-game club-fee summary may follow the person and dates independently of the transaction type and direction filters.

![Club finance example with tabs, report filters and Excel export marked](../media/club-finance-report-en.png)

1. Select Finance. 2. Set the dates, type, subject and direction. 3. Export the applied result to Excel.

A report can be empty because the dates, subject or movement filters are too narrow. An entry hold, its settlement and its later release are separate movements. Read the type and subject before concluding a player was charged twice. Share exports only with staff authorized to see the selected club and accounts.

### Set club chip issuing and exclusive packages

- **Allow owner to issue free chips** in **Finance** controls whether the club owner can issue chips without buying them. If off, the owner has to buy club chips with diamonds from Shop when a package is available. Save **Financial settings** and check the result before telling the owner which option to use.
- Under **Exclusive chip packages**, select **Add package** or edit the existing one. Enter a name, optional description, a positive whole chip amount and a positive whole diamond price, and set **Available in this club’s Shop**. Save and verify the availability status. **Archive** makes a package unavailable. If creation is unconfirmed and **Retry save** appears, retry the same request before changing the fields.
- Each exclusive package is offered to the owner of that club and credits the owner’s wallet in that club’s currency. The generic conversion package in the [platform shop](admin-commerce.md) has a separate audience and setup.

## Review new clubs and profile changes

Open **Admin notifications → Pending reviews** and choose **Review request**. A new club awaiting approval does not appear in search and cannot accept new members. A club profile change can also require approval. The published version stays visible while the proposal is pending.

1. Read who submitted the request and when. Confirm which club you are reviewing.
2. Compare **Published** and **Proposed** values. Review the displayed name, description, images, logo and contact links that changed.
3. Add an optional review note when it would help explain your decision to the owner. The page indicates that the note is emailed to them.
4. Choose **Approve** or **Reject request**, and confirm only after checking the target. A rejected profile edit leaves the published values unchanged.
5. If the page reports that someone else reviewed or changed the request, use **Refresh request** and check the current status before acting again.

**Email recipients** sets who receives platform review alerts. Add each valid address in its own row, remove blank or obsolete rows and save. The list only sends notifications. Super admin access must be assigned separately through the platform’s authorized process.

## Player management

1. Open **Player management** and search by name, username, email or player ID.
2. Open the matching account and check the player ID. Use **Previous** and **Next** when several result pages match.
3. Review the account overview and **Club memberships**. A user can have different membership status, game counts, and wallet state in each club.
4. On the relevant membership, review the verified club-currency balance if present, **Last game**, and **Live games** when displayed. **No wallet** and a zero balance describe different states.

Use this view to investigate a specific, authorized request. Club balances in this view are distinct from platform diamonds. Use [Diamond transfer](admin-commerce.md) for platform diamond adjustments. Keep account details in the appropriate private support channel.

## Platform games

Open **Platform games** and expand the installed game. The display name and game card image affect the appearance of the game in clubs. Review availability both for the whole game and for each variant. Changing a display label leaves the rules for that variant in place. Use **Shop** to manage the game licence price and audience.

### Set running costs and tiers

- The **Single** running cost is listed separately. For **Sit-and-Go** and **Tournament**, set the **Overall** and **Per game** prices. The owner pays the overall event fee plus any applicable fee for each game. This pricing is distinct from the participant’s entry amount in club currency.
- **Player tiers** override the overall event fee using the highest threshold met by the actual number of participants at the first start. Late entrants do not recalculate that first overall fee.
- **Club member tiers** replace the complete schedule at the highest matching count. The count uses active human club members and excludes the owner, invited and suspended accounts, and bots. Each threshold must be unique within its group.
- **Club-specific prices** lists clubs with a licence for this game. Pick the club by name or ID, turn on **Use custom prices**, fill the complete schedule and save. Turn the custom switch off and save to use platform pricing again. New starts use the saved prices. An event’s overall fee stays fixed after its first start.
- If the **Games** tab is available in club details, its game row leads to that club’s pricing. If the club is missing from the pricing list, first check the searched name/ID and whether it holds the game licence.

### Configure Backgammon bots and analysis

On a version with **Bots and analysis**, open it under Backgammon. Review Beginner, Intermediate, Advanced and Grandmaster bot settings separately. For each level, the three move-selection percentages must be whole values totaling 100%. They describe move selection, while **Maximum move error** limits the allowed error on the 0–1 range. Read any difference the editor displays between the post-game analysis depth and the Grandmaster depth. Save once valid and check the confirmation. Already started games keep their settings. If someone changed the settings elsewhere, reload the saved values and compare them before retrying.

## Common questions

**Can a club owner use these pages?** Access requires the platform super admin role. A club owner can manage their own club using [Club owner](club-owner.md).

**Why are the club’s game fees different from the platform default?** Check for a complete club-specific schedule, then look at the club member tier and, for an event, the participant count at its first start.

**Why can a player see the old club logo after an edit?** The profile change may be awaiting review. Compare Published and Proposed on the pending request and check the decision status.
