+++
title = "GetItemTraitInformation"
api_version = "101051"
category = "General"
+++

# GetItemTraitInformation

Retrieves information about the trait of an item in a specific inventory slot.

## Signature

```lua
GetItemTraitInformation(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The index of the slot within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemTraitInformation | [ItemTraitInformation|#ItemTraitInformation] | Information about the item's trait. |

## Example

```lua
local traitInformation = GetItemTraitInformation(bagId, slotIndex)
local sortOrder = ZO_GetItemTraitInformation_SortOrder(traitInformation)
