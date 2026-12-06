+++
title = "UseQuestItem"
api_version = "101051"
category = "General"
+++

# UseQuestItem

Uses the quest item associated with a specific condition index for the given quest and step.

## Signature

```lua
UseQuestItem(*luaindex* _journalQuestIndex_, *luaindex* _stepIndex_, *luaindex* _conditionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| stepIndex | luaindex | The index of the quest step. |
| conditionIndex | luaindex | The index of the specific condition for the quest item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
UseQuestItem(inventorySlot.questIndex, inventorySlot.stepIndex, inventorySlot.conditionIndex)
