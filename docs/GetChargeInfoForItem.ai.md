+++
title = "GetChargeInfoForItem"
api_version = "101051"
category = "General"
+++

# GetChargeInfoForItem

Returns the current charge count and maximum charge capacity for an item in a specific bag and slot.

## Signature

```lua
GetChargeInfoForItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| charges | integer | The current charge count of the item. |
| maxCharges | integer | The maximum charge capacity of the item. |

## Example

```lua
local charges, maxCharges = GetChargeInfoForItem(BAG_BACKPACK, 1)
