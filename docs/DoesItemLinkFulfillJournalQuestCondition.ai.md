+++
title = "DoesItemLinkFulfillJournalQuestCondition"
api_version = "101051"
category = "General"
+++

# DoesItemLinkFulfillJournalQuestCondition

Checks if an item link fulfills a specific condition for a quest step.

## Signature

```lua
DoesItemLinkFulfillJournalQuestCondition(*string* _link_, *luaindex* _journalQuestIndex_, *luaindex* _stepIndex_, *luaindex* _conditionIndex_, *bool:nilable* _isSelfCrafted_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link to check. |
| journalQuestIndex | luaindex | The index of the journal quest. |
| stepIndex | luaindex | The index of the quest step. |
| conditionIndex | luaindex | The index of the condition. |
| isSelfCrafted | bool:nilable | Whether the item is self-crafted. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fulfillsCondition | bool | True if the item link fulfills the condition, otherwise false. |

## Example

No examples found in call sites.
