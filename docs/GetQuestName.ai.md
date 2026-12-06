+++
title = "GetQuestName"
api_version = "101051"
category = "General"
+++

# GetQuestName

Returns the name of the quest with the specified ID.

## Signature

```lua
GetQuestName(*integer* _questId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The ID of the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the quest. |
| numMarketProducts | integer | The number of market products associated with the quest. |
| showGemIcon | bool | Whether to show a gem icon for the quest. |

## Example

```lua
local questName = GetQuestName(questId)
