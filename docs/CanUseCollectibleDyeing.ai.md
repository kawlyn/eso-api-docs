+++
title = "CanUseCollectibleDyeing"
api_version = "101051"
category = "Collectibles"
+++

# CanUseCollectibleDyeing

Determines if the player can use collectible dyeing features.

## Signature

```lua
CanUseCollectibleDyeing()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleDyeingAllowed | bool | None |

## Example

```lua
if CanUseCollectibleDyeing() then
    ZO_MenuBar_SetDescriptorEnabled(self.tabs, self.collectiblesTabDescriptor, true)
end
