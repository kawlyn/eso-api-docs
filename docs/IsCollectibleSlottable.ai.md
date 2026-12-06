+++
title = "IsCollectibleSlottable"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleSlottable

Checks if a collectible can be slotted.

## Signature

```lua
IsCollectibleSlottable(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSlottable | bool | True if the collectible can be slotted, false otherwise. |

## Example

```lua
local canSlot = IsCollectibleSlottable(12345)
