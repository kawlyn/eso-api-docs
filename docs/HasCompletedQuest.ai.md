+++
title = "HasCompletedQuest"
api_version = "101051"
category = "General"
+++

# HasCompletedQuest

Checks whether the player has completed the specified quest.

## Signature

```lua
HasCompletedQuest(*integer* _questId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The ID of the quest to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasCompleted | bool | True if the quest is completed, false otherwise. |

## Example

```lua
local questId = 12345
if questId ~= 0 and not HasCompletedQuest(questId) then
    -- Logic to handle incomplete quest
end
