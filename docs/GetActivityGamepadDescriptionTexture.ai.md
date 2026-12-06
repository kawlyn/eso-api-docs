+++
title = "GetActivityGamepadDescriptionTexture"
api_version = "101051"
category = "General"
+++

# GetActivityGamepadDescriptionTexture

Retrieves the gamepad-specific texture name for a given activity ID.

## Signature

```lua
GetActivityGamepadDescriptionTexture(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| descriptionTextureGamepad | textureName | The texture name for the gamepad description. |

## Example

```lua
local descriptionTextureGamepad = GetActivityGamepadDescriptionTexture(activityId)
