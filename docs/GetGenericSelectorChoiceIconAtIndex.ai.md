+++
title = "GetGenericSelectorChoiceIconAtIndex"
api_version = "101051"
category = "General"
+++

# GetGenericSelectorChoiceIconAtIndex

Returns the texture name for the icon of a specific choice in a generic selector at the given index.

## Signature

```lua
GetGenericSelectorChoiceIconAtIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the choice in the generic selector. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| choiceIcon | textureName | The texture name for the icon of the choice. |

## Example

```lua
local choiceTexture = GetGenericSelectorChoiceIconAtIndex(1)
