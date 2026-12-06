+++
title = "GetGenericSelectorChoiceSelectionHighlightOverrideAtIndex"
api_version = "101051"
category = "General"
+++

# GetGenericSelectorChoiceSelectionHighlightOverrideAtIndex

Retrieves the texture name for the selection highlight override at a specific index.

## Signature

```lua
GetGenericSelectorChoiceSelectionHighlightOverrideAtIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the selector choice. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| selectionHighlightOverride | textureName | The texture name for the selection highlight override. |

## Example

```lua
local highlightTexture = DEFAULT_HIGHLIGHT

if HasGenericSelectorChoiceSelectionHighlightOverrideAtIndex(itemIndex) then
    highlightTexture = GetGenericSelectorChoiceSelectionHighlightOverrideAtIndex(itemIndex)
end
