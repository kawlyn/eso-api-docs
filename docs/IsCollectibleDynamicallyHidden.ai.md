+++
title = "IsCollectibleDynamicallyHidden"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleDynamicallyHidden

Determines if a collectible is hidden based on dynamic conditions, such as locked state or requirements.

## Signature

```lua
IsCollectibleDynamicallyHidden(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDynamicallyHidden | bool | True if the collectible is hidden by dynamic conditions, otherwise false. |

## Example

```lua
local isHidden = IsCollectibleDynamicallyHidden(collectibleId)
