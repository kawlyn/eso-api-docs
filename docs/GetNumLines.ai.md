+++
title = "GetNumLines"
api_version = "101051"
category = "General"
+++

# GetNumLines

Returns the number of lines a label control occupies.

## Signature

```lua
GetNumLines()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLines | integer | The number of lines the label occupies. |

## Example

```lua
local label = CONTROL:GetNamedChild("Label")
local lines = label:GetNumLines()
if lines <= 5 then
    -- Logic to handle fitting text
end
