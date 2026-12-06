+++
title = "ZoUTF8StringLength"
api_version = "101051"
category = "General"
+++

# ZoUTF8StringLength

Returns the length of a UTF-8 string.

## Signature

```lua
ZoUTF8StringLength(*string* _string_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| string | string | The UTF-8 string to measure. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| length | integer | The length of the string in characters. |

## Example

```lua
local text = "Test"
local length = ZoUTF8StringLength(text)
if length >= 2 then
    print("Text is valid.")
end
