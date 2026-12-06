+++
title = "GetCollectibleInfo"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleInfo

Retrieves information about a collectible based on its ID.

## Signature

```lua
GetCollectibleInfo(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the collectible. |
| description | string | The description of the collectible. |
| icon | textureName | The icon path for the collectible. |
| deprecatedLockedIcon | textureName | The icon path for a locked collectible. |
| unlocked | bool | Whether the collectible is unlocked. |
| purchasable | bool | Whether the collectible is purchasable. |
| isActive | bool | Whether the collectible is currently active. |
| categoryType | [CollectibleCategoryType|#CollectibleCategoryType] | The category type of the collectible. |
| hint | string | The hint text for the collectible. |

## Example

```lua
local collectibleId = 12345
local name, description, icon, _, _, _, _, categoryType, hint = GetCollectibleInfo(collectibleId)
print("Collectible Name: " .. name)
