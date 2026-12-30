# TEST CASES

## TC-LOGIN-001: Valid login opens the inventory page

**Priority:** High

**Preconditions:**
- You're on https://www.saucedemo.com/
- You're logged out

**Steps:**
1. Enter `standard_user` in Username.
2. Enter `secret_sauce` in Password.
3. Click Login.

**Expected result:**
- The inventory page opens (the URL ends in `/inventory.html`).
- The "Products" heading and product list are visible.
- No error message appears.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-LOGIN-002: Wrong password shows "Username and password do not match any user in this service."

**Priority:** High

**Preconditions:**
- You're on https://www.saucedemo.com/
- You're logged out

**Steps:**
1. Enter `standard_user` in Username.
2. Enter a wrong password such as `secret_sauce_1` in Password.
3. Click Login.

**Expected result:**
- The website returns an error: “Epic sadface: Username and password do not match any user in this service”

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-LOGIN-003: Empty username or password is rejected (negative)

**Priority:** High

**Preconditions:**
- You're on https://www.saucedemo.com/
- You're logged out

**Steps:**
1. Click Login.

**Expected result:**
- The website returns an error: “Epic sadface: Username is required”

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-LOGIN-004: `locked_out_user` can't log in (negative)

**Priority:** High

**Preconditions:**
- You're on https://www.saucedemo.com/
- You're logged out

**Steps:**
1. Enter `locked_out_user` in Username.
2. Enter `secret_sauce` in Password.
3. Click Login.

**Expected result:**
- The website returns an error: “Epic sadface: Sorry, this user has been locked out.”

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-PRODUCT-001: All products display a name, price, and image

**Priority:** High

**Preconditions:**
- You're on https://www.saucedemo.com/
- You're logged in as `standard_user`.
- You're on the inventory page.

**Steps:**
1. Examine all products displayed on the inventory page.
2. Verify that each product has a name.
3. Verify that each product has a displayed price.
4. Verify that each product has a product image.
5. Check that all product images load successfully and are not broken.

**Expected result:**
- All products display a product name.
- All products display a price.
- All products display an image.
- No missing information or broken images are present.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-SORT-001: Sort products by Name (A to Z)

**Priority:** Medium

**Preconditions:**
- You're on https://www.saucedemo.com/
- You're logged in as `standard_user`.
- You're on the inventory page.

**Steps:**
1. Click the product sorting dropdown.
2. Select **Name (A to Z)**.
3. Examine the displayed product names.

**Expected result:**
- Products are arranged alphabetically in ascending order.
- The first product name comes alphabetically before the remaining products.
- The last product name comes alphabetically after the remaining products.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-SORT-002: Sort products by Name (Z to A)

**Priority:** Medium

**Preconditions:**
- You're on the inventory page.
- You're logged in as `standard_user`.

**Steps:**
1. Click the product sorting dropdown.
2. Select **Name (Z to A)**.
3. Examine the displayed product names.

**Expected result:**
- Products are arranged alphabetically in descending order.
- The first product name comes alphabetically after the remaining products.
- The last product name comes alphabetically before the remaining products.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-SORT-003: Sort products by Price (Low to High)

**Priority:** Medium

**Preconditions:**
- You're on the inventory page.
- You're logged in as `standard_user`.

**Steps:**
1. Click the product sorting dropdown.
2. Select **Price (low to high)**.
3. Examine the displayed product prices.

**Expected result:**
- Products are arranged according to ascending price.
- The cheapest product appears first.
- The most expensive product appears last.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-SORT-004: Sort products by Price (High to Low)

**Priority:** Medium

**Preconditions:**
- You're on the inventory page.
- You're logged in as `standard_user`.

**Steps:**
1. Click the product sorting dropdown.
2. Select **Price (high to low)**.
3. Examine the displayed product prices.

**Expected result:**
- Products are arranged according to descending price.
- The most expensive product appears first.
- The cheapest product appears last.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-CART-001: Adding an item updates the cart badge

**Priority:** High

**Preconditions:**
- You're logged in as `standard_user`.
- You're on the inventory page.
- Your shopping cart is empty.

**Steps:**
1. Locate the **Sauce Labs Backpack** product.
2. Click its **Add to cart** button.
3. Observe the shopping cart icon.

**Expected result:**
- The selected product is added to the shopping cart.
- The cart badge displays `1`.
- The product's button changes from **Add to cart** to **Remove**.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-CART-002: Removing an item updates the cart and badge

**Priority:** High

**Preconditions:**
- You're logged in as `standard_user`.
- You're on the inventory page.
- The shopping cart contains at least one item.

**Steps:**
1. Locate a product that has already been added to the cart.
2. Click its **Remove** button.
3. Observe the shopping cart badge.
4. Open the shopping cart.
5. Examine the cart contents.

**Expected result:**
- The selected product is removed from the shopping cart.
- The cart badge decreases accordingly.
- The removed product no longer appears in the cart.
- If the cart becomes empty, the cart badge disappears.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-CART-003: Cart contents remain after navigating between pages

**Priority:** Medium

**Preconditions:**
- You're logged in as `standard_user`.
- You're on the inventory page.
- Your shopping cart is initially empty.

**Steps:**
1. Add the **Sauce Labs Backpack** to the shopping cart.
2. Add another product to the shopping cart.
3. Open the shopping cart.
4. Verify that both products are displayed.
5. Click **Continue Shopping** to return to the inventory page.
6. Open the shopping cart again.
7. Examine the cart contents.

**Expected result:**
- Both products remain in the shopping cart after navigating between pages.
- The cart badge continues to display the correct item count.
- No products are unexpectedly removed or duplicated.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-CHECKOUT-001: Checkout is blocked when the first name is missing

**Priority:** High

**Preconditions:**
- You're logged in as `standard_user`.
- Your shopping cart contains at least one item.
- You're on the checkout information page (`/checkout-step-one.html`).

**Steps:**
1. Leave the First Name field empty.
2. Enter `Doe` in the Last Name field.
3. Enter `12345` in the Postal Code field.
4. Click **Continue**.

**Expected result:**
- Checkout cannot proceed to the next step.
- The website displays the error: "Error: First Name is required".
- The user remains on the checkout information page.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-CHECKOUT-002: Checkout is blocked when the last name is missing

**Priority:** High

**Preconditions:**
- You're logged in as `standard_user`.
- Your shopping cart contains at least one item.
- You're on the checkout information page.

**Steps:**
1. Enter `John` in the First Name field.
2. Leave the Last Name field empty.
3. Enter `12345` in the Postal Code field.
4. Click **Continue**.

**Expected result:**
- Checkout cannot proceed to the next step.
- The website displays the error: "Error: Last Name is required".
- The user remains on the checkout information page.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-CHECKOUT-003: Checkout is blocked when the postal code is missing

**Priority:** High

**Preconditions:**
- You're logged in as `standard_user`.
- Your shopping cart contains at least one item.
- You're on the checkout information page.

**Steps:**
1. Enter `John` in the First Name field.
2. Enter `Doe` in the Last Name field.
3. Leave the Postal Code field empty.
4. Click **Continue**.

**Expected result:**
- Checkout cannot proceed to the next step.
- The website displays the error: "Error: Postal Code is required".
- The user remains on the checkout information page.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-CHECKOUT-004: Completing checkout displays an order confirmation

**Priority:** High

**Preconditions:**
- You're logged in as `standard_user`.
- Your shopping cart contains at least one item.
- You're on the inventory page.

**Steps:**
1. Open the shopping cart.
2. Click **Checkout**.
3. Enter `John` in the First Name field.
4. Enter `Doe` in the Last Name field.
5. Enter `12345` in the Postal Code field.
6. Click **Continue**.
7. Review the order summary.
8. Click **Finish**.

**Expected result:**
- The checkout process proceeds successfully.
- The order confirmation page is displayed.
- The website displays the message: "Thank you for your order!"
- The order is marked as successfully completed.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-CHECKOUT-005: Item total plus tax equals the final total

**Priority:** High

**Preconditions:**
- You're logged in as `standard_user`.
- Your shopping cart contains at least two products.
- You're on the checkout overview page (`/checkout-step-two.html`).

**Steps:**
1. Examine the prices of all products in the order summary.
2. Calculate the sum of the individual product prices.
3. Compare the calculated amount with the displayed Item total.
4. Note the displayed Tax amount.
5. Add the Item total and Tax amount.
6. Compare the calculated amount with the displayed Total.

**Expected result:**
- The displayed Item total equals the sum of all product prices.
- The displayed Tax amount is correctly calculated.
- The final Total equals the Item total plus Tax.
- No calculation discrepancies are present.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-CHECKOUT-006: Checkout behavior with an empty shopping cart

**Priority:** Medium

**Preconditions:**
- You're logged in as `standard_user`.
- Your shopping cart is empty.
- You're on the shopping cart page.

**Steps:**
1. Verify that no products are displayed in the shopping cart.
2. Examine the available checkout options.
3. Attempt to locate and click the **Checkout** button, if available.
4. Observe the website's behavior.

**Expected result:**
- The shopping cart displays no products.
- Record whether the Checkout button is unavailable or whether the website allows checkout to proceed.
- If checkout is allowed, record whether the website displays an error, an empty order summary, or allows the transaction to continue.
- No successful order should be completed without any products.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-REGRESSION-001: Valid login still opens the inventory page after application changes

**Priority:** High

**Preconditions:**
- A code or application change has been implemented.
- You're logged out.
- The application is accessible at https://www.saucedemo.com/.

**Steps:**
1. Enter `standard_user` in Username.
2. Enter `secret_sauce` in Password.
3. Click **Login**.
4. Observe the resulting page.

**Expected result:**
- Login succeeds.
- The inventory page opens (the URL ends in `/inventory.html`).
- The "Products" heading and product list are visible.
- No error message appears.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-REGRESSION-002: Adding an item to the cart still works after application changes

**Priority:** High

**Preconditions:**
- A code or application change has been implemented.
- You're logged in as `standard_user`.
- You're on the inventory page.
- Your shopping cart is empty.

**Steps:**
1. Locate the **Sauce Labs Backpack** product.
2. Click **Add to cart**.
3. Observe the shopping cart badge.
4. Open the shopping cart.
5. Verify the selected product.

**Expected result:**
- The selected product is successfully added to the shopping cart.
- The cart badge displays `1`.
- The selected product appears in the shopping cart.
- No errors occur during the process.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---

## TC-REGRESSION-003: Completing checkout still works after application changes

**Priority:** High

**Preconditions:**
- A code or application change has been implemented.
- You're logged in as `standard_user`.
- Your shopping cart contains at least one item.

**Steps:**
1. Open the shopping cart.
2. Click **Checkout**.
3. Enter `John` in the First Name field.
4. Enter `Doe` in the Last Name field.
5. Enter `12345` in the Postal Code field.
6. Click **Continue**.
7. Review the order summary.
8. Click **Finish**.

**Expected result:**
- Checkout proceeds successfully.
- The order confirmation page is displayed.
- The website displays "Thank you for your order!".
- No unexpected errors prevent order completion.

**Actual result:** *(Fill in after running)*

**Status:** Pass/Fail

---