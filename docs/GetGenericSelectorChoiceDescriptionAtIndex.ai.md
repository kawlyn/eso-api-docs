+++
title = "GetGenericSelectorChoiceDescriptionAtIndex"
api_version = "101051"
category = "General"
+++

# GetGenericSelectorChoiceDescriptionAtIndex

Returns the description text for a generic selector choice at the specified index.

## Signature

```lua
GetGenericSelectorChoiceDescriptionAtIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the generic selector choice. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| choiceDescription | string | The description text of the generic selector choice. |

## Example

```lua
local description = GetGenericSelectorChoiceDescriptionAtIndex(1)
