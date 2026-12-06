+++
title = "GetQuestItemInfo"
api_version = "101051"
category = "General"
+++

# GetQuestItemInfo

Retrieves information about items associated with a specific quest condition, including the icon, stack count, name, and item ID.

## Signature

```lua
GetQuestItemInfo(luaindex journalQuestIndex, luaindex stepIndex, luaindex conditionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | Index of the quest in the journal. |
| stepIndex | luaindex | Index of the quest step. |
| conditionIndex | luaindex | Index of the condition within the step. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconFilename | textureName | Texture filename of the item icon. |
| stackCount | integer | Number of items in the stack. |
| name | string | Name of the item. |
| questItemId | integer | Unique ID of the quest item. |

## Example

```lua
for stepIndex = QUEST_MAIN_STEP_INDEX, GetJournalQuestNumSteps(questIndex) do
    for conditionIndex = 1, GetJournalQuestNumConditions(questIndex, stepIndex) do
        local icon, stack, name, questItemId = GetQuestItemInfo(questIndex, stepIndex, conditionIndex)
        -- Process item data
    end
end
