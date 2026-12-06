+++
title = "GetAlchemyItemTraits"
api_version = "101051"
category = "General"
+++

# GetAlchemyItemTraits

Retrieves trait information for an alchemy reagent item located in a specific bag and slot.

## Signature

```lua
GetAlchemyItemTraits([Bag|#Bag] reagentBagId, integer reagentSlotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| reagentBagId | [Bag|#Bag] | The ID of the bag containing the reagent. |
| reagentSlotIndex | integer | The index of the slot within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| trait | string:nilable | The name of the trait on the item. |
| icon | textureName:nilable | The texture name for the trait icon. |
| matchIcon | textureName:nilable | The texture name for the match icon. |
| cancellingTrait | string:nilable | The name of the cancelling trait. |
| conflictIcon | textureName:nilable | The texture name for the conflict icon. |

## Example

```lua
local bagId = 0
local slotIndex = 1
local traitInfo = GetAlchemyItemTraits(bagId, slotIndex)
