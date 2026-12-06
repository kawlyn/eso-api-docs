+++
title = "AbandonQuest"
api_version = "101051"
category = "General"
+++

# AbandonQuest

Removes a quest from the player's journal.

## Signature

```lua
AbandonQuest(*luaindex* _journalQuestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | Index of the quest in the journal to abandon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AbandonQuest(dialog.data.questIndex)
