+++
title = "GetNumSmithingImprovementItems"
api_version = "101051"
category = "General"
+++

# GetNumSmithingImprovementItems

Returns the number of items available for smithing improvement.

## Signature

```lua
GetNumSmithingImprovementItems()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numImprovementItems | integer | The number of smithing improvement items. |

## Example

```lua
local numItems = GetNumSmithingImprovementItems()
for i = 1, numItems do
    local item = GetSmithingImprovementItem(i)
    -- Process item
end
