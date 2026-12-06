+++
title = "IsCountSingularForm"
api_version = "101051"
category = "General"
+++

# IsCountSingularForm

Determines if a number is singular, typically used to select the correct grammatical form for currency names.

## Signature

```lua
IsCountSingularForm(*integer* _number_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| number | integer | The number to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSingular | bool | True if the number is singular, false otherwise. |

## Example

```lua
local isSingular = IsCountSingularForm(1)
