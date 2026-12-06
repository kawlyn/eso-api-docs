+++
title = "GetPendingItemPost"
api_version = "101051"
category = "General"
+++

# GetPendingItemPost

Retrieves the bag, slot, and quantity of the item currently being posted to the trading house.

## Signature

```lua
GetPendingItemPost()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bag | Bag | The bag containing the item being posted. |
| slot | integer | The slot number of the item being posted. |
| quantity | integer | The quantity of the item being posted. |

## Example

```lua
local postedBag, postedSlot, postedQuantity = GetPendingItemPost()
if postedQuantity > 0 then
    -- Item is currently being posted
end
