+++
title = "GetParticipatingWorldEventStep"
api_version = "101051"
category = "General"
+++

# GetParticipatingWorldEventStep

Gets the ID of the current participating world event instance and the ID of the current step definition for the player.

## Signature

```lua
GetParticipatingWorldEventStep()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The ID of the participating world event instance. |
| stepDefId | integer | The ID of the current step definition. |

## Example

```lua
local worldEventInstanceId, stepDefId = GetParticipatingWorldEventStep()
self.worldEventInstanceId = worldEventInstanceId
self.stepDefId = stepDefId

local isInDynamicEvent = worldEventInstanceId ~= 0
