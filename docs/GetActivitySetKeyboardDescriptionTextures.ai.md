+++
title = "GetActivitySetKeyboardDescriptionTextures"
api_version = "101051"
category = "General"
+++

# GetActivitySetKeyboardDescriptionTextures

Retrieves the texture names for the description icons displayed on the keyboard interface for a specific activity set.

## Signature

```lua
GetActivitySetKeyboardDescriptionTextures(*integer* _activitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The unique ID of the activity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| descriptionTextureSmallKeyboard | textureName | The texture name for the small description icon on the keyboard interface. |
| descriptionTextureLargeKeyboard | textureName | The texture name for the large description icon on the keyboard interface. |

## Example

```lua
local descriptionTextureSmallKeyboard, descriptionTextureLargeKeyboard = GetActivitySetKeyboardDescriptionTextures(activitySetId)
