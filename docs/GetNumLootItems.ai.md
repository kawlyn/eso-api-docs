+++
title = "GetNumLootItems"
api_version = "101051"
category = "General"
+++

# GetNumLootItems

Returns the number of items currently in the loot window.

## Signature

```lua
GetNumLootItems()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of items in the loot window. |

## Example

```lua
local numLootItems = GetNumLootItems()
for i = 1, numLootItems do
    local lootId, name, icon, count, displayQuality, value, isQuest, isStolen, lootType, isLockedSetPiece, canBeUsedToLearn = GetLootItemInfo(i)
end
