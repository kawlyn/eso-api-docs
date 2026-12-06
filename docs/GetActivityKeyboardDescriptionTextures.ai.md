+++
title = "GetActivityKeyboardDescriptionTextures"
api_version = "101051"
category = "General"
+++

# GetActivityKeyboardDescriptionTextures

Returns the texture names for the keyboard description icons for a specific activity.

## Signature

```lua
GetActivityKeyboardDescriptionTextures(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The unique identifier of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| descriptionTextureSmallKeyboard | textureName | The texture name for the small keyboard description. |
| descriptionTextureLargeKeyboard | textureName | The texture name for the large keyboard description. |

## Example

```lua
local descriptionTextureSmallKeyboard, descriptionTextureLargeKeyboard = GetActivityKeyboardDescriptionTextures(activityId)
