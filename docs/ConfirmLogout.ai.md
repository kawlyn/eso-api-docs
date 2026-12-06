+++
title = "ConfirmLogout"
api_version = "101051"
category = "General"
+++

# ConfirmLogout

Confirms a logout action with a boolean flag, a logout type, and an initial result.

## Signature

```lua
ConfirmLogout(*bool* _quitGame_, *[LogoutType|#LogoutType]* _option_, *[LogoutResult|#LogoutResult]* _initialResult_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| quitGame | bool | Indicates whether the game should quit. |
| option | [LogoutType|#LogoutType] | The type of logout action. |
| initialResult | [LogoutResult|#LogoutResult] | The initial result of the logout attempt. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ConfirmLogout(true, LOGOUT_TYPE_FORCED, LOGOUT_RESULT_DISALLOWED)
