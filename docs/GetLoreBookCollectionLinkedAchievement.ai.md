+++
title = "GetLoreBookCollectionLinkedAchievement"
api_version = "101051"
category = "General"
+++

# GetLoreBookCollectionLinkedAchievement

Returns the achievement ID associated with a specific lore book collection index and category index.

## Signature

```lua
GetLoreBookCollectionLinkedAchievement(luaindex categoryIndex, luaindex collectionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | None |
| collectionIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | None |

## Example

```lua
local achievementId = GetLoreBookCollectionLinkedAchievement(categoryIndex, collectionIndex)
if achievementId ~= 0 then
    -- Achievement is linked
end
