+++
title = "GetNearestQuestCondition"
api_version = "101051"
category = "General"
+++

# GetNearestQuestCondition

Finds the nearest quest condition of the specified type.

## Signature

```lua
GetNearestQuestCondition(considerType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| considerType | integer | The type of quest condition to consider. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| foundValidCondition | bool | True if a valid condition was found. |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| stepIndex | luaindex | The index of the quest step. |
| conditionIndex | luaindex | The index of the condition. |

## Example

No examples found in call sites.
