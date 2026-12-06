+++
title = "GetJournalQuestConditionInfo"
api_version = "101051"
category = "General"
+++

# GetJournalQuestConditionInfo

Retrieves information about a specific condition in a quest step, including text, status, and visibility.

## Signature

```lua
GetJournalQuestConditionInfo(luaindex journalQuestIndex, luaindex stepIndex, luaindex conditionIndex, bool useShortDescription)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | Index of the quest in the journal. |
| stepIndex | luaindex | Index of the step within the quest. |
| conditionIndex | luaindex | Index of the condition within the step. |
| useShortDescription | bool | If true, returns the short description text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| conditionText | string | The text description of the condition. |
| current | integer | The current count of the condition. |
| max | integer | The maximum count required for the condition. |
| isFailCondition | bool | True if the condition causes the step to fail. |
| isComplete | bool | True if the condition is met. |
| isCreditShared | bool | True if the credit for this condition is shared. |
| isVisible | bool | True if the condition is visible. |
| conditionType | [QuestConditionType|#QuestConditionType] | The type of the condition. |

## Example

```lua
local conditionText, curCount, maxCount, isFailCondition, isConditionComplete, _, isVisible = GetJournalQuestConditionInfo(questIndex, stepIndex, conditionIndex)
