+++
title = "GetQuestToolCount"
api_version = "101051"
category = "General"
+++

# GetQuestToolCount

Returns the number of tools associated with a specific quest in the journal.

## Signature

```lua
GetQuestToolCount(luaindex journalQuestIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| toolCount | integer | The number of tools for the specified quest. |

## Example

```lua
local questIndex = 1
if IsValidQuestIndex(questIndex) then
    for toolIndex = 1, GetQuestToolCount(questIndex) do
        local icon, stack, _, name, questItemId = GetQuestToolInfo(questIndex, toolIndex)
    end
end
