# Inventory → daily log workflow (decided Nov 30, 2026)

Rule: an item must be in inventory before it can be used. Consumption is recorded only through the daily log.

1. **Add a new item** (Inventory, Step 1): brand name, category (Feed, Medication & vaccines, Supplies, Tools & equipment), quantity, unit, warn-below level, expiry for medication, assigned to a house or "Storage (shared)".
2. **Receive stock** (Inventory, Step 2): deliveries are added to an existing item. Recorded as a "Stock in" movement (+qty).
3. **Use it** (Daily log → Consumption today): the caretaker picks items in stock for that house or shared storage and enters quantities. More than one item per log is allowed. Tools are excluded because they are not consumed.
4. **Save the log**: each item is deducted and recorded as a "Daily log" movement (−qty). Saving is blocked if a line has no item, no quantity, or more than is in stock.
5. **Results**: stock movements history (received and used), used per item, average per day, days of stock left, low-stock alerts, Overview consumption charts. Feed used in a log = sum of Feed-category lines.

Quantities can't be edited directly in the inventory list (the −/+ buttons were removed). Every change is either stock in or daily log use, so there's an audit trail.

Possible later additions: stock adjustment with a reason (spoilage, count correction), owner-approved; transfer between houses; cost per unit on stock-in so consumption feeds batch expenses.
