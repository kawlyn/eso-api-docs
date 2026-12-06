+++
title = "GetCompletedQuestInfo"
api_version = "101051"
category = "General"
+++

# GetCompletedQuestInfo

Retrieves the name and type of a completed quest.

## Signature

```lua
GetCompletedQuestInfo(*integer* _questId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The ID of the completed quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the completed quest. |
| questType | [QuestType|#QuestType] | The type of the completed quest. |

## Example

```lua
local _, completedQuestType = GetCompletedQuestInfo(questId)
