+++
title = "GetCurrentSmithingTraitItemCount"
api_version = "101051"
category = "General"
+++

# GetCurrentSmithingTraitItemCount

Returns the number of items available for a specific smithing trait index.

## Signature

```lua
GetCurrentSmithingTraitItemCount(*luaindex* _traitItemIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| traitItemIndex | luaindex | The index of the smithing trait item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of items available for the trait. |

## Example

```lua
local stackCount = GetCurrentSmithingTraitItemCount(data.traitIndex)
