+++
title = "GetCollectibleBlockReason"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleBlockReason

Returns the reason a collectible is blocked for a specific actor category.

## Signature

```lua
GetCollectibleBlockReason(*integer* _collectibleId_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |
| actorCategory | GameplayActorCategory | The actor category to check for block reasons. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| usageBlockReason | CollectibleUsageBlockReason | The block reason for the collectible and actor category. |

## Example

```lua
local usageBlockReason = GetCollectibleBlockReason(collectibleId, GAMEPLAY_ACTOR_CATEGORY_PLAYER)
if usageBlockReason ~= COLLECTIBLE_USAGE_BLOCK_REASON_NOT_BLOCKED then
    local formattedBlockReason = ZO_CachedStrFormat(ZO_CACHED_STR_FORMAT_NO_FORMATTER, GetString("SI_COLLECTIBLEUSAGEBLOCKREASON", usageBlockReason))
    -- Display formattedBlockReason
end
