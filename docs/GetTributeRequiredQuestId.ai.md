+++
title = "GetTributeRequiredQuestId"
api_version = "101051"
category = "General"
+++

# GetTributeRequiredQuestId

Returns the quest ID required for tribute.

## Signature

```lua
GetTributeRequiredQuestId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredQuestId | integer | The quest ID required for tribute. |

## Example

```lua
local questId = GetTributeRequiredQuestId()
local isQuestLocked = questId ~= 0 and not HasCompletedQuest(questId)
