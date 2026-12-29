# Super admin: platform Shop, diamonds and payment gateways

Use these menus with a platform administrator account. [Super admin navigation](super-admin.md) shows where to open them. For club-currency controls use [Club operations](club-operations.md). For the buyer's experience use [Wallet, Shop and Inventory](shop-wallet-data.md).

## Find and edit a platform Shop product

Open **Shop** from platform Home and expand a category. Numbers beside categories and subgroups count their products. Open a card to edit it. The card shows how the product is priced, its diamond amount, the audience and the availability switch. Backgammon cards may also show **2D** or **3D**.

| Category | Where to look |
|---|---|
| **Games** | Game licences, such as the licence a club buys to offer Backgammon. Check the product's price here and its run prices under [Platform games](super-admin.md#platform-games). |
| **Platform features** | Club capabilities, payments, streaming, chat, communication and badges. Check the subcategory to find the product. |
| **In-game features** | Game equipment, sounds, analysis or coach items and game communication. Look under the item group. Compatible games restrict the placement of game-specific equipment. |
| **Custom or uncategorized** | Expand the named category or subgroup used for a custom product. The count can help distinguish a collapsed category from an empty one. |

### Edit the product fields

1. Review **Name** and **Description** with the artwork or sound preview. Name is **2–100 characters** and description **2–1,000**. Existing packaged images and sounds can be updated with a replacement package.
2. Set **Audience** to Players, Clubs or Both when the field is editable. Built-in capabilities and some packaged types have a fixed audience. The audience on the card identifies the intended buyer. To check resale in a club shop, also check the club's own catalogue and permission to buy there.
3. Choose **One-time** or **Monthly** if editable. One-time is a single price. Monthly shows a separate diamond price field and uses recurring billing for eligible items. Some built-in licences, bots, themes, badges and club features have a fixed pricing model.
4. Set **Diamond price** using a whole number. A permitted zero-price item is free. A blank value can leave the item unpriced and unavailable. A club-currency conversion package requires a positive price and amount.
5. Set **Stock** to **Limited** and enter the remaining whole number, or choose **Unlimited**. A limited stock of zero shows that the item is out of stock. Stock and whether a product is published are separate controls.
6. Choose **Category** and **Subcategory**, or add a name if the desired group is missing. For **In-game features**, choose an **Item group** and select **Compatible games**. At least one game is required when the game-specific compatibility list is displayed. The **Communication** group works independently of that list, and owned chat, stickers and voice can be used together where supported.
7. **Save** the product. Check the card and turn on availability when it is ready. If the switch is disabled, check the **Needs price** or **Needs setup** message and the required artwork, package or other fields. Verify how the item looks in the intended buyer's Shop.

### Add, replace, download or stop selling a product

1. Choose **Add product** and select a template type. The screen offers board, checkers, dice, image set, general product, sticker set and badge templates. Download **Template** and the **Package guide** for the expected contents. Upload a **ZIP up to 24 MB**.
2. When the upload succeeds, the product opens for review. Check the group, thumbnail, equipment image or sound preview. For an item with separate portrait and landscape material, check both. Set its audience, price, stock and availability before expecting buyers to see it.
3. For an existing product, expand it and use **Download package** to retrieve its current package or **Replace package** to upload an updated one. After replacing, review the visuals, compatibility and sale status again.
4. To stop selling an item temporarily, turn its **Availability** switch off. The card goes back to Draft. **Delete** removes the item from the catalogue and asks for confirmation. Earlier purchase records are preserved.

### General club conversion package

In **Shop → Platform features → Payments**, expand the **general club conversion package**. Enter a positive whole **Club chip amount** and **Diamond price**. Save and enable the product. It is available to eligible owners and goes to the owner's wallet in the buying club's own currency. The owner checks the club and amount before purchasing. Set packages limited to one club from **Club management → [club] → Finance → Exclusive chip packages**. [Exclusive package instructions](super-admin.md#set-club-chip-issuance-and-exclusive-packages)

### Game item studio

1. From Home, open **Game item studio**. Choose a game and one of its available item types. Game and item choices depend on what the Studio supports.
2. Read the displayed guidance and expand the prompt preview if needed. Image types are shown with required dimensions, while sound types show their allowed clip length. Write up to **2,000 characters** in **Describe the design**, for example the materials, contrast, colors or the sound character you want.
3. For artwork, add up to **four JPG, PNG or WebP** references, each up to **12 MB** and **16 megapixels**. Crop or remove an image in its preview. Sound types use a text description. Read the page's note on what goes to the generation provider and submit only material you can use.
4. Choose **Generate shop draft**. While the generation is pending, the page shows its progress. Return to Studio to check the latest request if you leave. If the form reports work already in progress, check that request before submitting another.
5. When the draft is ready, choose **Review in shop**. Check the generated visuals or play the sound samples. Confirm product data, audience, grouping, compatible games, price and stock. Once ready, toggle availability in the Shop. Buyers see a product after it has been listed for sale.

## Diamond packages

From the secondary navigation on an admin page such as **Payment gateways**, open **Diamond packages**. Expand an existing row or choose **Add package**.

1. For a new package choose the **Package key** using lowercase letters and digits, optionally with single hyphens between groups, for example `starter-100`. The existing package key is read-only.
2. Enter the display **Name** and a positive whole **Diamond amount**. In **USD price (cents)**, use a positive number of cents. **1250** means **USD 12.50**.
3. Choose **Draft** while preparing a package, **Active** to offer it in the package flow, or **Retired** to withdraw it. Save, expand the card again if needed and verify the saved state.
4. This package price is for the package flow. The **Price per diamond (USD)** field on **Payment gateways** is a separate rate for automatic Stripe payments.

## Owner diamonds and purchase requests

Open **Owner diamonds** from the secondary admin navigation. In **Club-owner balances**, review the account, its clubs and the account's diamond balance. Open the account name to view the matching profile.

1. In **Purchase requests**, verify the owner or club shown on the request, package, number of diamonds and payment. A request may refer to the owner's personal diamond balance.
2. **Pending** requests can be confirmed after you have matched the payment through the authorized process. Enter the payment reference from the existing payment and choose **Confirm and credit**. The reference field needs at least three characters.
3. **Confirming** indicates a confirmation is being resolved. The reference is held read-only. Check its status before reusing the existing confirmation action. **Paid** shows a confirmed purchase. **Cancelled** indicates that request did not complete.
4. Check the resulting balance and report entry. If the payment is unclear, reconcile the same order before making an adjustment. For an automatic card payment, use its own payment status before following the manual purchase-request flow.

## Diamond transfer and financial report

### Adjust an account

1. Open **Diamond transfer**. Enter the exact Dr. Odds account ID or email and choose **Find account**. Verify the name, ID and current balance on the result card. The account name opens that person's profile.
2. Choose **Add** or **Deduct**. Enter a positive whole number of diamonds. If the shown balance includes fractions, still enter a whole amount for the adjustment.
3. Check target and direction, then choose **Add diamonds** or **Deduct diamonds**. The change uses the selected account's platform diamond balance. Read the confirmation and compare the updated balance. To locate the outcome later, use the report on the same page.
4. If you receive an error after submitting, check for an existing report row before performing another adjustment. Club wallet transfers are explained in [Club operations](club-operations.md).

### Filter, interpret and export diamond transactions

Scroll to **Diamond financial report**.

![Annotated diamond report with filters, totals and Excel export](../media/diamond-report-en.png)

1. Set the date range. Filter **Account** by name, email, username or ID. Choose a **Category**, **Transaction type** and **Account direction** as needed. Use **Apply filters**. **Reset filters** restores the full selection.
2. Categories include adjustments, game charges, licences, purchases and platform Shop. The narrower transaction types include platform and club diamond transfers, Split Club, diamond purchases, game licence purchases, charges for running games, refunds of game charges and Shop purchases.
3. Check totals for diamonds added, diamonds deducted and game running charges. Each row gives the movement, sender and receiver, amount and date. A game record can also show its mode and club. An administrator adjustment row can identify the authorized account that performed it. Use **Previous** or **Next** for more rows.
4. Choose **Export Excel** to download the applied result. If the report asks to narrow the filters, tighten the period or account and apply again. Keep the file in a private finance or support channel.

**Where is the adjustment?** Look up the exact account in the report, check both directions and set the transaction type to the platform adjustment where useful. If an item moved from the club rather than the platform, use the club transfer type. A game fee and a refund may show as separate records.

## Payment gateways

Open **Payment gateways**. For the platform Stripe form, distinguish **Approve Stripe for the platform and clubs** from **Enable gateway**. Approval permits use of the Stripe option. Enabling the platform gateway makes its own payment flow available once configured. Eligible clubs configure and enable their own gateways separately.

1. Enter **Price per diamond (USD)** with up to two decimal places, from **0.01** to **999999.99**. For example, `0.50` means 50 cents per diamond. The form here takes US dollars. **Diamond packages** uses total price in cents for each package.
2. For a new connection, leave **Enable gateway** off while the authorized payment administrator enters the **Stripe API key** in its designated field and saves to get the **Webhook address**. Use the address shown on the form for the same Stripe account. Enter the corresponding **Webhook signing secret** in its own field. An empty field marked with the saved-secret placeholder keeps the saved value.
3. After the connection has been verified, set approval and enable the gateway as intended, then save. If the secure connection status is pending, have the authorized payment administrator check it before enabling. Use the product's displayed guidance for the setup.
4. The club form uses **Club currency units per USD 1** as a positive whole number. For example, **1,000 club units per USD 1** means one club unit costs **USD 0.001**. The club form offers its own setup guide and automatic or manual connection mode.
5. **Buy diamonds** credits the platform diamond wallet. **Top up wallet** in an eligible club credits that club's wallet. If the club action is missing, check the club's payment capability, platform approval and the club gateway's enabled state.
6. For payment issues, use the payment reference, approximate time and status from the authorized support channel. Confirm the exact payment or refund in the report before adjusting a balance. Keep payment keys and card details out of tickets and chat.
