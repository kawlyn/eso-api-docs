+++
title = "SetMapToQuestStepEnding"
api_version = "101051"
category = "General"
+++

# SetMapToQuestStepEnding

Sets the map view to the ending location of a quest step.

## Signature

```lua
SetMapToQuestStepEnding(luaindex journalQuestIndex, luaindex stepIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| stepIndex | luaindex | The index of the quest step. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setMapResult | SetMapResultCode | The result of the map setting operation. |

## Example

```lua
local result = SetMapToQuestStepEnding(journalQuestIndex, stepIndex)
if result ~= SET_MAP_RESULT_FAILED then
    -- Map set successfully
end
