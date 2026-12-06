+++
title = "UseQuestTool"
api_version = "101051"
category = "General"
+++

# UseQuestTool

Attempts to use a quest tool item from the inventory or quest journal.

## Signature

```lua
UseQuestTool(luaindex journalQuestIndex, luaindex toolIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| toolIndex | luaindex | The index of the specific tool item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
UseQuestTool(1, 0)
