+++
title = "GetCollectiblePlayerFxWhileHarvestingType"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectiblePlayerFxWhileHarvestingType

Returns the player effect type while harvesting for a specific collectible.

## Signature

```lua
GetCollectiblePlayerFxWhileHarvestingType(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playerFxWhileHarvestingType | [PlayerFxWhileHarvestingType]:nilable | The player effect type while harvesting. |

## Example

```lua
local overrideType = GetCollectiblePlayerFxOverrideType(collectibleId)
if overrideType == PLAYER_FX_OVERRIDE_TYPE_HARVEST then
    local overrideSubtype = GetCollectiblePlayerFxWhileHarvestingType(collectibleId)
    if overrideSubtype then
        local subcategoryText = GetString("SI_PLAYERFXWHILEHARVESTINGTYPE", overrideSubtype)
    end
end
