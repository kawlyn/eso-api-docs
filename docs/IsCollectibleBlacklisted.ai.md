+++
title = "IsCollectibleBlacklisted"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleBlacklisted

Checks if a collectible is blacklisted and returns a boolean value indicating the result.

## Signature

```lua
IsCollectibleBlacklisted(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBlacklisted | bool | True if the collectible is blacklisted, false otherwise. |

## Example

```lua
local isBlacklisted = IsCollectibleBlacklisted(12345)
