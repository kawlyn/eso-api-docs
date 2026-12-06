+++
title = "GetNumLastCraftingResultLearnedTraits"
api_version = "101051"
category = "General"
+++

# GetNumLastCraftingResultLearnedTraits

Returns the number of traits learned from the last crafting action.

## Signature

```lua
GetNumLastCraftingResultLearnedTraits()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLearnedTraits | integer | The number of traits learned from the last crafting action. |

## Example

```lua
local numLearnedTraits = GetNumLastCraftingResultLearnedTraits()
for i = 1, numLearnedTraits do
    -- Process learned traits
end
