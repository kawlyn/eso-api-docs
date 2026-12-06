+++
title = "ClearCollectibleNewStatus"
api_version = "101051"
category = "Collectibles"
+++

# ClearCollectibleNewStatus

Clears the new status of a collectible.

## Signature

```lua
ClearCollectibleNewStatus(integer collectibleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible whose new status is to be cleared. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local collectibleId = 12345
ClearCollectibleNewStatus(collectibleId)
