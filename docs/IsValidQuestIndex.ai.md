+++
title = "IsValidQuestIndex"
api_version = "101051"
category = "General"
+++

# IsValidQuestIndex

Checks if a specific index corresponds to a valid quest in the journal.

## Signature

```lua
IsValidQuestIndex(journalQuestIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isValid | bool | True if the index is valid, false otherwise. |

## Example

```lua
for i = 1, MAX_JOURNAL_QUESTS do
    if IsValidQuestIndex(i) then
        -- Handle valid quest
    end
end
