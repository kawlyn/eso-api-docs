+++
title = "IsJournalQuestInCurrentMapZone"
api_version = "101051"
category = "General"
+++

# IsJournalQuestInCurrentMapZone

Determines if a journal quest is located in the current map zone.

## Signature

```lua
IsJournalQuestInCurrentMapZone(luaindex questIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questIndex | luaindex | The index of the journal quest to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInCurrentZone | bool | True if the quest is in the current map zone, false otherwise. |

## Example

```lua
local shouldAddQuest = IsJournalQuestInCurrentMapZone(questIndex)
