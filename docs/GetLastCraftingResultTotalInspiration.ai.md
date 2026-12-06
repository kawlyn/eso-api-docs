+++
title = "GetLastCraftingResultTotalInspiration"
api_version = "101051"
category = "General"
+++

# GetLastCraftingResultTotalInspiration

Retrieves the total amount of inspiration gained from the last crafting action.

## Signature

```lua
GetLastCraftingResultTotalInspiration()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| totalInspiration | integer | The total amount of inspiration gained from the last crafting action. |

## Example

```lua
local totalInspiration = GetLastCraftingResultTotalInspiration()
if totalInspiration > 0 then
    PlaySound(SOUNDS.CRAFTING_GAINED_INSPIRATION)
end
