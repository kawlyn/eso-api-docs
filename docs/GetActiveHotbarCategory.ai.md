+++
title = "GetActiveHotbarCategory"
api_version = "101051"
category = "General"
+++

# GetActiveHotbarCategory

Returns the category of the currently active hotbar slot.

## Signature

```lua
GetActiveHotbarCategory()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hotbarCategory | HotBarCategory | The category of the currently active hotbar slot. |

## Example

```lua
local playerActiveHotbarCategory = GetActiveHotbarCategory()
if playerActiveHotbarCategory == HOTBAR_CATEGORY_PRIMARY then
    -- Logic for primary hotbar
end
