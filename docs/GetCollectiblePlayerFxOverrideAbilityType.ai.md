+++
title = "GetCollectiblePlayerFxOverrideAbilityType"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectiblePlayerFxOverrideAbilityType

Returns the player FX override ability type for a specific collectible.

## Signature

```lua
GetCollectiblePlayerFxOverrideAbilityType(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playerFxOverrideAbilityType | [#PlayerFxOverrideAbilityType]:nilable | The player FX override ability type for the collectible. |

## Example

```lua
local overrideSubtype = GetCollectiblePlayerFxOverrideAbilityType(collectibleId)
