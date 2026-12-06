+++
title = "SetMapToQuestCondition"
api_version = "101051"
category = "General"
+++

# SetMapToQuestCondition

Sets the map view to a specific quest condition.

## Signature

```lua
SetMapToQuestCondition(journalQuestIndex, stepIndex, conditionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| stepIndex | luaindex | The index of the quest step. |
| conditionIndex | luaindex | The index of the quest condition. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setMapResult | [SetMapResultCode|#SetMapResultCode] | The result of the map setting operation. |

## Example

```lua
local result = SetMapToQuestCondition(questIndex, stepIndex, conditionIndex)
