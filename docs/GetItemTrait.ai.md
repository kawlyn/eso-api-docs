+++
title = "GetItemTrait"
api_version = "101051"
category = "General"
+++

# GetItemTrait

Returns the trait type of the item in the specified bag and slot.

## Signature

```lua
GetItemTrait(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | Bag | The bag containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| trait | ItemTraitType | The trait type of the item. |

## Example

```lua
local trait = GetItemTrait(INVENTORY_BACKPACK, 1)
