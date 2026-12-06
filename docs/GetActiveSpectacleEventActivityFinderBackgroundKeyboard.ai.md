+++
title = "GetActiveSpectacleEventActivityFinderBackgroundKeyboard"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventActivityFinderBackgroundKeyboard

Returns the texture name for the background of the activity finder associated with the specified active spectacle event ID.

## Signature

```lua
GetActiveSpectacleEventActivityFinderBackgroundKeyboard(activeSpectacleEventId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundTexture | textureName | The texture name for the background. |

## Example

```lua
local activityFinderBackground = GetActiveSpectacleEventActivityFinderBackgroundKeyboard(self.activeSpectacleEventId)
self.backgroundTexture:SetTexture(activityFinderBackground)
