+++
title = "GetCollectiblePlayerFxOverrideType"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectiblePlayerFxOverrideType

Retrieves the player FX override type for a specific collectible.

## Signature

```lua
GetCollectiblePlayerFxOverrideType(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playerFxOverrideType | [PlayerFxOverrideType|#PlayerFxOverrideType]:nilable | The player FX override type for the collectible. |

## Example

```lua
local overrideType = GetCollectiblePlayerFxOverrideType(collectibleId)
