+++
title = "GetItemRequiredChampionPoints"
api_version = "101051"
category = "General"
+++

# GetItemRequiredChampionPoints

Retrieves the champion points required to equip an item in a specific slot.

## Signature

```lua
GetItemRequiredChampionPoints(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredChampionPoints | integer | The required champion points. |

## Example

```lua
local bagId = INVENTORY_BACKPACK
local slotIndex = 1
local requiredChampionPoints = GetItemRequiredChampionPoints(bagId, slotIndex)
