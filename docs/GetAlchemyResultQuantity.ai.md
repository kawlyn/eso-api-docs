+++
title = "GetAlchemyResultQuantity"
api_version = "101051"
category = "General"
+++

# GetAlchemyResultQuantity

Calculates the total quantity of alchemy results based on the specified number of iterations and the provided solvent slot.

## Signature

```lua
GetAlchemyResultQuantity([Bag|#Bag] solventBagId, integer solventSlotIndex, integer numIterations)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| solventBagId | [Bag|#Bag] | The bag ID containing the solvent. |
| solventSlotIndex | integer | The slot index of the solvent. |
| numIterations | integer | The number of iterations to calculate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| resultQuantity | integer | The total quantity of the resulting item. |

## Example

```lua
local bagId, slotIndex = 0, 0 -- Example values
local quantity = GetAlchemyResultQuantity(bagId, slotIndex, 3)
