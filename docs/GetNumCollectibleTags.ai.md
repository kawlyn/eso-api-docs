+++
title = "GetNumCollectibleTags"
api_version = "101051"
category = "Collectibles"
+++

# GetNumCollectibleTags

Returns the number of tags associated with the specified collectible.

## Signature

```lua
GetNumCollectibleTags(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTags | integer | The number of tags associated with the collectible. |

## Example

```lua
local numTags = GetNumCollectibleTags(12345)
