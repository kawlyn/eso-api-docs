+++
title = "GetMaxGenericSelectorChoices"
api_version = "101051"
category = "General"
+++

# GetMaxGenericSelectorChoices

Returns the maximum number of selectable choices allowed in a generic selector.

## Signature

```lua
GetMaxGenericSelectorChoices()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxSelectedChoices | integer | The maximum number of selectable choices allowed in the generic selector. |

## Example

```lua
local numCurrentSelections = GetNumGenericSelectorSelectedChoices()
local maxChoices = GetMaxGenericSelectorChoices()
if numCurrentSelections > maxChoices then
    -- Handle selection limit exceeded
end
