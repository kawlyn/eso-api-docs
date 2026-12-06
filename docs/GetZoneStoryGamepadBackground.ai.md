+++
title = "GetZoneStoryGamepadBackground"
api_version = "101051"
category = "General"
+++

# GetZoneStoryGamepadBackground

Returns the texture file path for the gamepad background of a zone story.

## Signature

```lua
GetZoneStoryGamepadBackground(zoneId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundFile | textureName | The texture file path for the zone story background. |

## Example

```lua
local zoneId = 1
local backgroundFile = GetZoneStoryGamepadBackground(zoneId)
print(backgroundFile)
