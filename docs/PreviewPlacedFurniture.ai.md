+++
title = "PreviewPlacedFurniture"
api_version = "101051"
category = "General"
+++

# PreviewPlacedFurniture

Previews a placed piece of furniture in the item preview system.

## Signature

```lua
PreviewPlacedFurniture(*id64* _furnitureId_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture to preview. |
| variation | luaindex | The variation index of the furniture. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PreviewPlacedFurniture(self.furnitureId, variationIndex)
