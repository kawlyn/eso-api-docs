+++
title = "GetActiveSpectacleEventDisplayName"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventDisplayName

Returns the display name of the active spectacle event for the specified ID.

## Signature

```lua
GetActiveSpectacleEventDisplayName(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the spectacle event. |

## Example

```lua
local spectacleName = GetActiveSpectacleEventDisplayName(spectacleId)
topSection:AddLine(spectacleName)
