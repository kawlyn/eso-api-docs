+++
title = "GetLootItemInfo"
api_version = "101051"
category = "General"
+++

# GetLootItemInfo

Returns information about an item in the current loot window.

## Signature

```lua
GetLootItemInfo(*luaindex* _lootIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lootIndex | luaindex | The index of the item in the loot window. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| lootId | integer | The unique identifier of the loot item. |
| name | string | The name of the loot item. |
| icon | textureName | The texture path for the item icon. |
| count | integer | The quantity of the item. |
| quality | integer | The quality level of the item. |
| value | integer | The value of the item. |
| isQuest | bool | True if the item is part of a quest. |
| stolen | bool | True if the item is stolen. |
| lootType | [LootItemType|#LootItemType] | The type of loot item. |
| isLockedSetPiece | bool | True if the item is a locked set piece. |
| canBeUsedToLearn | bool | True if the item can be used to learn a skill. |

## Example

```lua
local numLootItems = GetNumLootItems()
for i = 1, numLootItems do
    local lootId, name, icon, count, quality, value, isQuest, stolen, lootType, isLockedSetPiece, canBeUsedToLearn = GetLootItemInfo(i)
    -- Process item data
end
