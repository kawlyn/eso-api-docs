+++
title = "DidLineWrap"
api_version = "101051"
category = "General"
+++

# DidLineWrap

Checks if a text control's content wraps to a new line.

## Signature

```lua
DidLineWrap()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| didLineWrap | bool | Returns true if the text wraps to a new line, otherwise false. |

## Example

```lua
if myControl:DidLineWrap() then
    -- Adjust height or layout based on wrapping
end
