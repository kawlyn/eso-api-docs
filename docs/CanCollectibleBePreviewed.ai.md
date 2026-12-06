+++
title = "CanCollectibleBePreviewed"
api_version = "101051"
category = "Collectibles"
+++

# CanCollectibleBePreviewed

Checks whether a specific collectible can be previewed in the user interface.

## Signature

```lua
CanCollectibleBePreviewed(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canCollectibleBePreviewed | bool | True if the collectible can be previewed, false otherwise. |

## Example

```lua
local canPreview = CanCollectibleBePreviewed(collectibleId)
