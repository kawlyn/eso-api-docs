+++
title = "IsCollectiblePurchasable"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectiblePurchasable

Checks whether a collectible is purchasable.

## Signature

```lua
IsCollectiblePurchasable(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPurchasable | bool | True if the collectible is purchasable, false otherwise. |

## Example

```lua
local collectibleId = 12345
if IsCollectiblePurchasable(collectibleId) then
    print("Collectible is purchasable.")
end
