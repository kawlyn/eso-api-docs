+++
title = "CanItemBeRetraited"
api_version = "101051"
category = "General"
+++

# CanItemBeRetraited

Checks if an item in a specific bag and slot can be retraited.

## Signature

```lua
CanItemBeRetraited(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeRetraited | bool | True if the item can be retraited, false otherwise. |

## Example

```lua
local canRetrait = CanItemBeRetraited(INVENTORY_BACKPACK, 0)
