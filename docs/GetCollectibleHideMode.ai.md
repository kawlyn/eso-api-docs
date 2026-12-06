+++
title = "GetCollectibleHideMode"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleHideMode

Returns the hide mode for a collectible, indicating whether it is hidden, always hidden, or hidden only when locked.

## Signature

```lua
GetCollectibleHideMode(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hideMode | CollectibleHideMode | The hide mode for the collectible. |

## Example

```lua
local hideMode = GetCollectibleHideMode(collectibleId)
if hideMode == COLLECTIBLE_HIDE_MODE_ALWAYS then
    -- Handle always hidden case
end
