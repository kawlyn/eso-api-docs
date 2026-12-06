+++
title = "GetCurrentSmithingMaterialItemCount"
api_version = "101051"
category = "General"
+++

# GetCurrentSmithingMaterialItemCount

Returns the number of items of a specific material available for a specific smithing pattern.

## Signature

```lua
GetCurrentSmithingMaterialItemCount(*luaindex* _patternIndex_, *luaindex* _materialIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex | The index of the smithing pattern. |
| materialIndex | luaindex | The index of the material. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of items available. |

## Example

```lua
local stackCount = GetCurrentSmithingMaterialItemCount(patternIndex, materialIndex)
