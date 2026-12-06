+++
title = "GetIsQuestSharable"
api_version = "101051"
category = "General"
+++

# GetIsQuestSharable

Returns true if the specified quest can be shared with group members, otherwise returns false.

## Signature

```lua
GetIsQuestSharable(luaindex journalQuestIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSharable | bool | True if the quest can be shared with group members, otherwise false. |

## Example

```lua
local questIndex = 1
if GetIsQuestSharable(questIndex) and IsUnitGrouped("player") then
    AddMenuItem("Share Quest", function() ShareQuest(questIndex) end)
end
