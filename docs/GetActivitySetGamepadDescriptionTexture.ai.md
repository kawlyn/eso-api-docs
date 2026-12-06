+++
title = "GetActivitySetGamepadDescriptionTexture"
api_version = "101051"
category = "General"
+++

# GetActivitySetGamepadDescriptionTexture

Retrieves the texture name for the gamepad description of a specific activity set.

## Signature

```lua
GetActivitySetGamepadDescriptionTexture(*integer* _activitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The unique identifier of the activity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| descriptionTextureGamepad | textureName | The texture name for the gamepad description. |

## Example

```lua
local descriptionTextureGamepad = GetActivitySetGamepadDescriptionTexture(activitySetId)
