+++
title = "CanAcceptActiveSpectacleEventQuest"
api_version = "101051"
category = "General"
+++

# CanAcceptActiveSpectacleEventQuest

Checks whether a specific active spectacle event quest can be accepted.

## Signature

```lua
CanAcceptActiveSpectacleEventQuest(activeSpectacleEventId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canAcceptQuest | bool | True if the quest can be accepted, false otherwise. |

## Example

```lua
local canAccept = CanAcceptActiveSpectacleEventQuest(12345)
if canAccept then
    -- Logic to accept the quest
end
