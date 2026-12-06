+++
title = "IsMultiLine"
api_version = "101051"
category = "General"
+++

# IsMultiLine

Checks if the edit box allows multiple lines of text.

## Signature

```lua
IsMultiLine()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isMultiLine | bool | True if the edit box allows multiple lines of text, otherwise false. |

## Example

```lua
if not editBox:IsMultiLine() then
    -- Handle single-line logic
end
