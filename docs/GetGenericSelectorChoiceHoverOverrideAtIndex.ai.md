+++
title = "GetGenericSelectorChoiceHoverOverrideAtIndex"
api_version = "101051"
category = "General"
+++

# GetGenericSelectorChoiceHoverOverrideAtIndex

Returns the texture override for the hover state of a generic selector choice at the specified index.

## Signature

```lua
GetGenericSelectorChoiceHoverOverrideAtIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the generic selector choice. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hoverOverride | textureName | The texture name to use for the hover state, or nil if no override is set. |

## Example

```lua
local hoverTexture = GetGenericSelectorChoiceHoverOverrideAtIndex(1)
