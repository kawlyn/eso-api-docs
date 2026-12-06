+++
title = "GetItemArmoryBuildList"
api_version = "101051"
category = "General"
+++

# GetItemArmoryBuildList

Returns a list of armory build names associated with a specific item slot.

## Signature

```lua
GetItemArmoryBuildList(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| buildList | string | A table of strings containing the names of the armory builds. |

## Example

```lua
local armoryBuildList = { GetItemArmoryBuildList(INVENTORY_BACKPACK, 1) }
