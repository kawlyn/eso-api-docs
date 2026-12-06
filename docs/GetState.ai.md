+++
title = "GetState"
api_version = "101051"
category = "General"
+++

# GetState

Retrieves the current state of the object it is called on.

## Signature

```lua
GetState()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| state | string | The current state of the object. |

## Example

```lua
local currentState = boxControl:GetState()
