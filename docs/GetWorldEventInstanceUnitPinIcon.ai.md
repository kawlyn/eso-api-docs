+++
title = "GetWorldEventInstanceUnitPinIcon"
api_version = "101051"
category = "Group & Instance"
+++

# GetWorldEventInstanceUnitPinIcon

Retrieves the texture name for a world event instance unit pin icon, optionally ignoring animated textures.

## Signature

```lua
GetWorldEventInstanceUnitPinIcon(integer worldEventInstanceId, string unitTag, bool ignoreAnimatedIcon)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The ID of the world event instance. |
| unitTag | string | The unit tag of the target unit. |
| ignoreAnimatedIcon | bool | If true, returns the static icon instead of the animated icon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mapIcon | textureName | The texture name of the unit pin icon. |

## Example

```lua
local worldEventInstanceId = 12345
local unitTag = "player"
local REQUEST_ANIMATED_TEXTURE = false
local icon = GetWorldEventInstanceUnitPinIcon(worldEventInstanceId, unitTag, REQUEST_ANIMATED_TEXTURE)
