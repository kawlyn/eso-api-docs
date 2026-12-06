+++
title = "GetItemType"
api_version = "101051"
category = "General"
+++

# GetItemType

Retrieves the item type and specialized item type for an item in a specific bag and slot.

## Signature

```lua
GetItemType(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID to check. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemType | [ItemType|#ItemType] | The type of the item. |
| specializedItemType | [SpecializedItemType|#SpecializedItemType] | The specialized type of the item. |

## Example

```lua
local itemType, specializedItemType = GetItemType(bagId, slotIndex)
