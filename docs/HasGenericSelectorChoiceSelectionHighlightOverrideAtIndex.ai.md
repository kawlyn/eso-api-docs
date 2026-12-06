+++
title = "HasGenericSelectorChoiceSelectionHighlightOverrideAtIndex"
api_version = "101051"
category = "General"
+++

# HasGenericSelectorChoiceSelectionHighlightOverrideAtIndex

Checks if a specific generic selector choice has a custom selection highlight texture override at the given index.

## Signature

```lua
HasGenericSelectorChoiceSelectionHighlightOverrideAtIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the generic selector choice. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSelectionOverride | bool | Returns `true` if a selection highlight override exists for the specified index; otherwise, returns `false`. |

## Example

```lua
local itemIndex = 1
if HasGenericSelectorChoiceSelectionHighlightOverrideAtIndex(itemIndex) then
    highlightTexture = GetGenericSelectorChoiceSelectionHighlightOverrideAtIndex(itemIndex)
end
