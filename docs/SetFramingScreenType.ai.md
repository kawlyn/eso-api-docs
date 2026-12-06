+++
title = "SetFramingScreenType"
api_version = "101051"
category = "General"
+++

# SetFramingScreenType

Sets the type of the framing screen.

## Signature

```lua
SetFramingScreenType([GameCameraFramingScreenType|#GameCameraFramingScreenType] screenType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| screenType | GameCameraFramingScreenType | The type of framing screen to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local framingType = GAME_CAMERA_FRAMING_SCREEN_TYPE_EMOTE
SetFramingScreenType(framingType)
