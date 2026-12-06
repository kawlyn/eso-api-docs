+++
title = "GetQuestToolQuestItemId"
api_version = "101051"
category = "General"
+++

# GetQuestToolQuestItemId

Returns the item ID for a quest tool based on the quest index and tool index.

## Signature

```lua
GetQuestToolQuestItemId(*luaindex* _journalQuestIndex_, *luaindex* _toolIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest. |
| toolIndex | luaindex | The index of the tool within the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questItemId | integer | The item ID of the quest tool. |

## Example

```lua
local questItemId = GetQuestToolQuestItemId(journalQuestIndex, toolIndex)
