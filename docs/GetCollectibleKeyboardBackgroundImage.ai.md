+++
title = "GetCollectibleKeyboardBackgroundImage"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleKeyboardBackgroundImage

Retrieves the background image texture name for a specific collectible on the keyboard interface.

## Signature

```lua
GetCollectibleKeyboardBackgroundImage(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundImage | textureName | The name of the background image texture. |

## Example

```lua
local textureName = GetCollectibleKeyboardBackgroundImage(collectibleId)
