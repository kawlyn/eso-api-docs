+++
title = "GetActiveSpectacleEventPhaseDescription"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventPhaseDescription

Returns the description of the current phase of the active spectacle event.

## Signature

```lua
GetActiveSpectacleEventPhaseDescription(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description of the current phase of the spectacle event. |

## Example

```lua
local phaseDescription = GetActiveSpectacleEventPhaseDescription(spectacleEventId)
