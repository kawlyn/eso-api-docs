+++
title = "GetLootQuestItemId"
api_version = "101051"
category = "General"
+++

# GetLootQuestItemId

Returns the quest item ID associated with the specified loot ID.

## Signature

```lua
GetLootQuestItemId(*integer* _lootId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lootId | integer | The ID of the loot item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questItemId | integer | The ID of the quest item associated with the loot. |

## Example

```lua
local questItemId = GetLootQuestItemId(lootId)
