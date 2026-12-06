+++
title = "CancelLogout"
api_version = "101051"
category = "General"
+++

# CancelLogout

Cancels the process of logging out.

## Signature

```lua
CancelLogout()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if not dialog.data.timerEffectivelyExpired then
    CancelLogout()
end
