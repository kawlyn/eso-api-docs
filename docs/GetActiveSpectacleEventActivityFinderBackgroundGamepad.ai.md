+++
title = "GetActiveSpectacleEventActivityFinderBackgroundGamepad"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventActivityFinderBackgroundGamepad

Retrieves the background texture for a specific spectacle event's activity finder on the gamepad interface.

## Signature

```lua
GetActiveSpectacleEventActivityFinderBackgroundGamepad(activeSpectacleEventId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundTexture | textureName | The name of the background texture to use. |

## Example

```lua
local activityFinderBackground = GetActiveSpectacleEventActivityFinderBackgroundGamepad(self.activeSpectacleEventId)
self.backgroundTexture:SetTexture(activityFinderBackground)
