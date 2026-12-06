+++
title = "DoesItemFulfillJournalQuestCondition"
api_version = "101051"
category = "General"
+++

# DoesItemFulfillJournalQuestCondition

Checks if an item in a specific slot fulfills a specific condition of a specific step in a specific journal quest.

## Signature

```lua
DoesItemFulfillJournalQuestCondition(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *luaindex* _journalQuestIndex_, *luaindex* _stepIndex_, *luaindex* _conditionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |
| journalQuestIndex | luaindex | The journal quest index. |
| stepIndex | luaindex | The step index. |
| conditionIndex | luaindex | The condition index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fulfillsCondition | bool | True if the item fulfills the condition, otherwise false. |

## Example

No examples found in call sites.
