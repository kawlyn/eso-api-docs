+++
title = "GetTextLength"
api_version = "101051"
category = "General"
+++

# GetTextLength

Returns the number of characters currently in the control.

## Signature

```lua
GetTextLength()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| textLength | integer | The number of characters currently in the control. |

## Example

```lua
local numCharacters = self.sendBody:GetTextLength()
