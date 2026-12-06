+++
title = "GetActiveSpectacleEventQuestIndex"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventQuestIndex

Returns the index of the active quest for a specific spectacle event, or nil if no quest is active.

## Signature

```lua
GetActiveSpectacleEventQuestIndex(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questIndex | luaindex:nilable | The index of the active quest, or nil if no quest is active. |

## Example

```lua
local eventId = 12345
local questIndex = GetActiveSpectacleEventQuestIndex(eventId)
if questIndex then
    -- Quest is active
end
