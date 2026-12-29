# Super admin: platform settings, appearance and announcements

These menus require platform administrator access. To find them and confirm whether a setting applies to the site or one club, start with [Super admin navigation](super-admin.md).

## Platform settings and menu visibility

Open **Platform settings** from platform Home. **System maintenance** has a separate action at the top. For the remaining sections, change the switches you need, scroll to **Save**, then read the result. If you changed a menu, open the relevant account and club afterward to check its visibility.

![Annotated example of maintenance, club creation, owner chat and owner menu settings](../media/platform-settings-en.png)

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

### System maintenance

Open **Platform settings → System maintenance** and read the status. Starting maintenance pauses access and game clocks across the platform. Use the controls only as the authorized maintenance operator during the approved window.

1. While the system is available, enter **Maximum downtime (minutes)** as a whole number from **1 to 1,440**. Choose **Start maintenance**.
2. Wait for the status to move from **Pausing** to **Maintenance is active**. Players see the notice and their remaining game time is preserved.
3. After the system is ready, choose **Finish maintenance**. During **Restoring**, players may see a reconnect message. When the status is available again, confirm normal access and ask affected players to use **Reconnect** when shown.
4. If the action was not confirmed, read the current state. An incomplete pause or restore may offer the retry for that stage. Coordinate with the maintenance operator before doing anything else.

## Feature controls

1. Open **Feature controls**. The cards are **Account registration** and **Game streaming**. Each card has an **Everyone** default.
2. Use **Account registration** to control new email registrations and the creation of new accounts through social sign-in. Existing users can still sign in. The registration card applies to everyone and does not offer club or account exceptions.
3. For **Game streaming**, open **Add or update an exception**. Choose **Club** or **Account**. Enter the exact club name or ID, or the account ID, email or username requested by the form. Choose **Enabled** or **Disabled**, then **Apply exception**.
4. The switches and **Apply exception** save immediately. Review the saved list after each change. Use the switch beside a rule to edit it or the remove control to let the next applicable setting take effect.

Streaming rules apply in this order **Account → Club → Everyone**. For example, when Everyone is off and a club has an Enabled exception, an eligible player in that club can use streaming in supported games. An account-level Disabled rule takes priority for that player. If the button is missing, verify the account, its club, the game and the relevant rule.

## Site themes

1. Open **Site themes** from platform Home. Preview **Dr.odds Classic**, **Noir Gold** and **Christmas · Holly Night** on their theme cards. **Active** identifies the current site theme.
2. In the intended card, choose **Apply to site**. Check for the **Active** badge and reopen Home to verify the result. If saving fails, check the active card again before retrying.
3. The site theme supplies the appearance for general screens and clubs that follow the site. A club with an active club theme keeps it in that club. A player's light, dark or system preference is a separate setting.

## Loading screen image

1. From platform Home, open **Loading screen image** and choose a still **PNG, WebP or JPEG** up to **3 MB** and **4,096 × 4,096 pixels**.
2. Check the **9:16 portrait preview**. Keep important content centered for screens where edges are cropped. Transparent PNG or WebP lets the current theme show through.
3. Choose **Save** and look for confirmation. Open the website or app again to check the next startup. The logo and progress bar are drawn over the image.
4. To restore the theme background, choose **Remove image**, then **Save**. After reopening, check the logo and progress bar over the theme.

![Annotated loading screen editor with choose, preview and save controls](../media/loading-screen-editor-en.png)

1. Choose the image.
2. Inspect the portrait preview.
3. Save, then reopen the site or app to confirm the startup appearance.

## Home page banners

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

## Platform entry pop-ups

From **Banner → Entry pop-ups**, choose **Login page** or **Platform lobby**. These pop-ups overlay the entry page and belong to the platform. For a specific club's entry announcement, use that club's settings instead.

1. Select the location and **Add pop-up**. Each location has its own order. The form supports up to **50 pop-ups** across both locations.
2. **Once** remembers dismissal in the visitor's browser for that login notice or for that platform account's lobby notice. A fresh browser or changed image can show it again. **Every entry** shows the notice on a new visit. Active notices open one at a time in their saved order.
3. Enter the **English image description** and **Persian image description**, up to **160 characters each**. Use a **JPG, PNG or WebP** up to **12 MB**. The editor keeps the image proportions and optimizes it to **600 KB** or less.
4. Enter a full HTTP or HTTPS **Link** only if the image should open a destination. For a login notice, check the destination as someone who has not signed in.
5. Review the display switches and order, then **Save**. Turn off a pop-up to hide it or use **Remove pop-up** to remove its row. Confirm removal for a previously saved row, then save the list.
6. If someone edited the settings while you were working, review your unsaved draft before choosing **Reload latest settings**. Reload replaces unsaved changes for both locations. When checking a Once pop-up, use a fresh browser context or an account that has not dismissed that lobby notice.

## Club owners group chat

1. Check the group access switch in **Platform settings**. For owners, access requires the enabled group and a qualifying active club with the **Club Owners Group Chat** shop item. Administrators can use **Club owners group chat** from platform Home to publish notices.
2. Tap **New post**. Enter message text up to **2,000 characters**, choose one **JPEG, PNG or WebP** image up to **12 MB** and crop it, or use **Add poll**. A post can include any of these.
3. For a poll, enter a question up to **500 characters** and add **2–8 different choices**, up to **200 characters each**. Choose **Publish** and check the new post appears. If submission is unclear, check the feed before creating another post.
4. Members can tap a poll choice to vote and choose another to update it. Tap a reaction to apply it, or tap it again to remove it. The displayed counts summarize votes and reactions. Select **Older posts** to load earlier announcements.
5. Choose **Club list** to search clubs in the group. Expand **Filters** for minimum or maximum player count, number of games or live games. For games played, pick last 7 or 30 days. Sort by name, players, games or live games and select **Apply filters**. Leave limits blank to keep them open and use **Clear filters** to start again.
6. Open a club card to see its public ID, player and game totals, live count, last statistics update and published contacts where listed. When an owner has an eligible destination for **Join**, it opens the union flow for the selected club. Use [Club unions and structure](club-community.md) for the steps there.

## Split Club pricing

1. Open **Split Club pricing** from platform Home. The form lists a rate for each supported role.
2. Enter a whole diamond amount of up to **12 digits per member**. **0** means free and a blank field clears the price. Choose **Save** and check the confirmation.
3. A split quote adds the original club roles' rates for the departing member and the selected downline. A blank price blocks the quote only when that role is present. For example, one member at **10 diamonds** and three at **4 diamonds each** cost **22 diamonds** in role charges.
4. Review the quote and the people selected before confirming a split. See [Club community and structure](club-community.md) for the owner and member workflow.
