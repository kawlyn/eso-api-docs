+++
title = "GetItemFunctionalQuality"
api_version = "101051"
category = "General"
+++

# GetItemFunctionalQuality

Retrieves the functional quality of an item in a specific bag and slot.

## Signature

```lua
GetItemFunctionalQuality(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| functionalQuality | [ItemQuality|#ItemQuality] | The functional quality of the item. |

## Example

```lua
local quality = GetItemFunctionalQuality(INVENTORY_BACKPACK, 1)
