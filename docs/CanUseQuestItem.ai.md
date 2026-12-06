+++
title = "CanUseQuestItem"
api_version = "101051"
category = "General"
+++

# CanUseQuestItem

Checks whether the player can use a quest item based on the provided quest journal index, step index, and condition index.

## Signature

```lua
CanUseQuestItem(journalQuestIndex, stepIndex, conditionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| stepIndex | luaindex | The index of the quest step. |
| conditionIndex | luaindex | The index of the specific condition for the item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canUse | bool | True if the player can use the item, false otherwise. |

## Example

```lua
return CanUseQuestItem(inventorySlot.questIndex, inventorySlot.stepIndex, inventorySlot.conditionIndex)
