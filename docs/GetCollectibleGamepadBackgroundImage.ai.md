+++
title = "GetCollectibleGamepadBackgroundImage"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleGamepadBackgroundImage

Returns the texture name for the background image of a collectible on the gamepad interface.

## Signature

```lua
GetCollectibleGamepadBackgroundImage(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundImage | textureName | The texture name for the collectible's background image. |

## Example

```lua
local texture = GetCollectibleGamepadBackgroundImage(collectibleId)
