+++
title = "GetJournalQuestConditionType"
api_version = "101051"
category = "General"
+++

# GetJournalQuestConditionType

Returns the type of a journal quest condition based on the provided indices and tracking level.

## Signature

```lua
GetJournalQuestConditionType(luaindex journalQuestIndex, luaindex stepIndex, luaindex conditionIndex, [TrackingLevel|#TrackingLevel] trackingLevel)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the journal quest. |
| stepIndex | luaindex | The index of the step within the quest. |
| conditionIndex | luaindex | The index of the condition within the step. |
| trackingLevel | [TrackingLevel|#TrackingLevel] | The tracking level to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | integer | The type of the condition. |

## Example

No examples found in call sites.
