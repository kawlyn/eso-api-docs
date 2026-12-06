+++
title = "GetQuestToolInfo"
api_version = "101051"
category = "General"
+++

# GetQuestToolInfo

Retrieves information about a specific tool associated with a quest in the journal.

## Signature

```lua
GetQuestToolInfo(luaindex journalQuestIndex, luaindex toolIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| toolIndex | luaindex | The index of the tool within the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconFilename | textureName | The texture file name for the tool icon. |
| stackCount | integer | The number of items in the stack. |
| isUsable | bool | Whether the tool can be used. |
| name | string | The localized name of the tool. |
| questItemId | integer | The unique ID of the quest item. |

## Example

```lua
local _, _, _, toolName, questItemId = GetQuestToolInfo(journalIndex, toolIndex)
local promptText = zo_strformat(GetString(SI_QUEST_USE_QUEST_ITEM_PROMPT), toolName)
