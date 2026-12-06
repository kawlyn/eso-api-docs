+++
title = "DoesCollectibleHaveVisibleAppearance"
api_version = "101051"
category = "Collectibles"
+++

# DoesCollectibleHaveVisibleAppearance

Checks if a collectible has a visible appearance.

## Signature

```lua
DoesCollectibleHaveVisibleAppearance(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasVisibleAppearance | bool | True if the collectible has a visible appearance, otherwise false. |

## Example

```lua
return DoesCollectibleHaveVisibleAppearance(collectibleId)
