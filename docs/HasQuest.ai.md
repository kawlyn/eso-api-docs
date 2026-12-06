+++
title = "HasQuest"
api_version = "101051"
category = "General"
+++

# HasQuest

Checks if the specified quest is active or accepted by the player.

## Signature

```lua
HasQuest(*integer* _questId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questId | integer | The ID of the quest to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasQuest | bool | True if the quest is active, false otherwise. |

## Example

```lua
local questId = 12345
if HasQuest(questId) then
    print("Quest is active")
end
