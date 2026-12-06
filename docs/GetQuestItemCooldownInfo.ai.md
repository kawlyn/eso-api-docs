+++
title = "GetQuestItemCooldownInfo"
api_version = "101051"
category = "General"
+++

# GetQuestItemCooldownInfo

Returns the remaining time and total duration of a quest item's cooldown.

## Signature

```lua
GetQuestItemCooldownInfo(*luaindex* _journalQuestIndex_, *luaindex* _stepIndex_, *luaindex* _conditionIndex_)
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
| remain | integer | The remaining time in seconds. |
| duration | integer | The total cooldown duration in seconds. |

## Example

```lua
remaining, duration = GetQuestItemCooldownInfo(itemData.questIndex, itemData.stepIndex, itemData.conditionIndex)
