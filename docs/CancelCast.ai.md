+++
title = "CancelCast"
api_version = "101051"
category = "General"
+++

# CancelCast

Cancels the current player cast action and returns a boolean indicating if the cast was successfully cancelled.

## Signature

```lua
CancelCast()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cancelled | bool | Indicates whether a cast was successfully cancelled. |

## Example

```lua
if IsPlayerGroundTargeting() then
    CancelCast()
    return
end
