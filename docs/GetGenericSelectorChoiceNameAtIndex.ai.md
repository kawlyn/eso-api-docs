+++
title = "GetGenericSelectorChoiceNameAtIndex"
api_version = "101051"
category = "General"
+++

# GetGenericSelectorChoiceNameAtIndex

Returns the name of a generic selector choice at the specified index.

## Signature

```lua
GetGenericSelectorChoiceNameAtIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the generic selector choice. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| choiceName | string | The name of the generic selector choice. |

## Example

```lua
local name = GetGenericSelectorChoiceNameAtIndex(1)
d(name)
