+++
title = "GetCollectibleDefaultNickname"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleDefaultNickname

Returns the default nickname for a collectible based on its ID.

## Signature

```lua
GetCollectibleDefaultNickname(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The default nickname string for the collectible. |

## Example

```lua
local nickname = GetCollectibleDefaultNickname(12345)
