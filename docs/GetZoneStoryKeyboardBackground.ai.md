+++
title = "GetZoneStoryKeyboardBackground"
api_version = "101051"
category = "General"
+++

# GetZoneStoryKeyboardBackground

Returns the texture file name for the keyboard background of a specific zone.

## Signature

```lua
GetZoneStoryKeyboardBackground(*integer* _zoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundFile | textureName | The texture file name for the zone's keyboard background. |

## Example

```lua
local zoneId = 1
local backgroundFile = GetZoneStoryKeyboardBackground(zoneId)
if backgroundFile then
    backgroundTexture:SetTexture(backgroundFile)
end
